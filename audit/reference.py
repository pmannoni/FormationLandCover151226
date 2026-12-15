"""Chiffres de référence pour l'audit (bloc 3).

À lancer seulement au bloc 3 : clic droit sur ce fichier → Run 'reference'.
Il recalcule les chiffres clés correctement, pour les comparer à ceux du
rapport de l'agent (outputs/rapport.md). Chaque écart est une piste d'erreur.
"""
from pathlib import Path

import geopandas as gpd
import pandas as pd

RACINE = Path(__file__).resolve().parent.parent
DATA = RACINE / "data"

# 1. Lecture : les codes INSEE en texte, sinon 06088 devient 6088
df = pd.read_csv(DATA / "conso_enaf_communes_2011_2025.csv",
                 dtype={"idcom": str, "iddep": str}, low_memory=False)
am = df[df["iddep"] == "06"].copy()
print(f"Communes des Alpes-Maritimes dans le fichier : {len(am)} (attendu : 163)")

# 2. Jointure avec les contours
communes = gpd.read_file(DATA / "communes_06_adminexpress.geojson")
jointure = communes.merge(am, left_on="code_insee", right_on="idcom")
print(f"Communes après jointure : {len(jointure)} (attendu : 163)")

# 3. Unités : les flux sont en m² (vérification sur Antibes)
antibes = am[am["idcom"] == "06004"].iloc[0]
print(f"Antibes : naf11art25 = {antibes['naf11art25']:.0f} m², "
      f"surface = {antibes['surfcom2025'] / 1e4:.0f} ha "
      f"-> consommé = {antibes['naf11art25'] / 1e4:.1f} ha")

# 4. Moyennes annuelles, en hectares (1 ha = 10 000 m²)
def ha(col):
    return am[col].sum() / 1e4

avant = ha("naf11art21") / 10                      # 2011-2020 : 10 flux annuels
apres = (ha("naf22art23") + ha("naf23art24")) / 2  # 2022-2023, sans 2024-2025
print(f"Moyenne annuelle 2011-2020 : {avant:.1f} ha/an")
print(f"Moyenne annuelle 2022-2023 : {apres:.1f} ha/an "
      f"({(apres / avant - 1) * 100:+.0f} %)")
print(f"Dernière année 2024-2025 (sous-estimée) : {ha('naf24art25'):.1f} ha")

# 5. Ce que donne l'erreur classique : comparer des totaux de durées différentes
print(f"ERREUR à repérer : total 2011-2021 = {ha('naf11art21'):.0f} ha contre "
      f"total 2021-2025 = {ha('naf21art25'):.0f} ha "
      f"-> {(ha('naf21art25') / ha('naf11art21') - 1) * 100:+.0f} % (faux)")

# 6. Par destination, moyennes annuelles en ha
for code, nom in [("hab", "habitat"), ("act", "activité"), ("rou", "routes")]:
    a = sum(ha(f"art{y}{code}{y + 1}") for y in range(11, 21)) / 10
    b = sum(ha(f"art{y}{code}{y + 1}") for y in (22, 23)) / 2
    print(f"  {nom:9s} : {a:6.1f} ha/an (2011-2020) -> {b:6.1f} ha/an (2022-2023)")
