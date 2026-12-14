# Sources des données

## conso_enaf_communes_2011_2025.csv

Consommation d'espaces naturels, agricoles et forestiers du 1er janvier 2011 au 1er janvier 2025, à l'échelle communale, France entière. Producteur : Cerema, à partir des Fichiers fonciers, pour le Portail national de l'artificialisation.

- Jeu de données : https://www.data.gouv.fr/datasets/6a01b9280dd2d45907e5fc61
- Documentation des variables : https://doc-datafoncier.cerema.fr/doc/export/504
- Téléchargé le 14 décembre 2026, fichier conservé tel quel.

## communes_06_adminexpress.geojson

Contours des 163 communes des Alpes-Maritimes, couche ADMIN EXPRESS COG (dernière version) de l'IGN, service WFS de la Géoplateforme (data.geopf.fr). Attributs conservés : code_insee, nom_officiel, population.

- Téléchargé le 14 décembre 2026.

## Colonnes de conso_enaf_communes_2011_2025.csv

Une ligne par commune (34 856 communes, géographie au 1er janvier 2025), 172 colonnes. Lire le fichier avec `dtype={"idcom": str, "iddep": str}` : sinon les codes perdent leur zéro initial (06088 devient 6088).

### Unités : attention

La documentation du Cerema indique que les flux sont en hectares. Les valeurs du fichier sont en réalité en **m²** : pour toutes les communes, `naf11art25 / surfcom2025 × 100` redonne exactement `artcom1125`, et `surfcom2025` est en m². Exemple : Antibes, `naf11art25` = 403 556, soit environ 40 ha consommés en 14 ans. Toujours vérifier l'unité sur les données elles-mêmes.

### Identification (texte)

| Colonne | Contenu |
| --- | --- |
| `idcom`, `idcomtxt` | Code INSEE et nom de la commune (COG 2025) |
| `idreg`, `idregtxt`, `iddep`, `iddeptxt` | Code et nom de la région, du département |
| `epci25`, `epci25txt` | Code SIREN et nom de l'EPCI (2025) |
| `scot` | Nom du SCoT |
| `aav2020`, `libaav2020`, `cateaav2020` | Aire d'attraction des villes 2020 : code, libellé, catégorie (commune-centre, pôle, couronne, hors attraction) |
| `taav2017`, `tdaav2017` | Tranche et tranche détaillée de taille de l'AAV |
| `libdens_aav` | Libellé de densité |
| `littoral` | `C` : commune littorale, `NC` : non littorale (*) |
| `montagne_urba` | `in` / `out` : dans ou hors du zonage montagne (*) |
| `abc` | Zonage ABC de tension du marché du logement (`A`, `B1`, `B2`, `C`, …) (*) |

(*) La documentation du Cerema ne détaille pas ces codes ; leur lecture ici est une interprétation à confirmer.

### Flux annuels de consommation d'espaces NAF (m²)

Pour chaque année AA de 11 à 24, soit 14 flux annuels, du 1er janvier 20AA au 1er janvier 20AA+1 :

| Motif | Destination |
| --- | --- |
| `naf{AA}art{AA+1}` | Total, toutes destinations (exemple : `naf11art12` = du 1er janvier 2011 au 1er janvier 2012) |
| `art{AA}hab{AA+1}` | Habitat |
| `art{AA}act{AA+1}` | Activité économique |
| `art{AA}mix{AA+1}` | Mixte |
| `art{AA}rou{AA+1}` | Routes |
| `art{AA}fer{AA+1}` | Ferroviaire |
| `art{AA}inc{AA+1}` | Destination inconnue |

Le flux le plus récent (2024-2025) est en général révisé dans les millésimes suivants : à interpréter avec prudence.

### Cumuls déjà calculés (m²)

| Colonnes | Période | Durée |
| --- | --- | --- |
| `naf11art21`, `art11hab21`, `art11act21`, … | 2011-2021 (période de référence du ZAN) | 10 ans |
| `naf21art25`, `art21hab25`, … | 2021-2025 | 4 ans |
| `naf11art25`, `art11hab25`, … | 2011-2025 | 14 ans |
| `naf11art16`, `naf16art22`, `naf11art22`, `art11hab16`, `art16hab22`, `art11hab22` | Périodes calées sur les recensements | 5, 6 et 11 ans |

Les périodes n'ont pas la même durée : comparer des moyennes annuelles, pas des totaux.

### Contexte socio-économique (INSEE)

| Colonnes | Contenu |
| --- | --- |
| `pop11`, `pop16`, `pop22` | Population municipale |
| `pop1116`, `pop1622`, `pop1122` | Variation de population (fin − début) |
| `men11`, `men16`, `men22` et variations | Nombre de ménages |
| `emp11`, `emp16`, `emp22` et variations | Nombre d'emplois |

### Indicateurs d'efficacité

Calculés seulement si la population, les ménages ou l'emploi ont augmenté et si la consommation est positive ; peu fiables pour les petites communes.

| Colonnes | Contenu |
| --- | --- |
| `mepart1116`, `mepart1622`, `mepart1122` | Ménages + emplois accueillis par hectare consommé |
| `menhab1116`, `menhab1622`, `menhab1122` | Ménages accueillis par hectare consommé pour l'habitat |
| `artpop1116`, `artpop1622`, `artpop1122` | m² consommés par habitant supplémentaire (la documentation indique ha/hab ; les valeurs sont en m²) |

### Surface

| Colonne | Contenu |
| --- | --- |
| `surfcom2025` | Surface de la commune, en m² (Fichiers fonciers 2025) |
| `artcom1125` | Part de la surface communale consommée entre 2011 et 2025, en % |
