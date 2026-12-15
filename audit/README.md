# Audit (bloc 3) : mode d'emploi

Objectif : prouver, ou non, que l'agent s'est trompé. On ne refait pas l'analyse, on la contrôle.

## Étape 1 · Obtenir les chiffres justes (2 min)

Clic droit sur `audit/reference.py` → **Run 'reference'**. La console affiche les chiffres de référence : nombre de communes, unités, moyennes annuelles avant et après 2021, détail par destination.

## Étape 2 · Comparer avec le rapport de l'agent (5 min)

Ouvrez `outputs/rapport.md`. Pour chaque chiffre du rapport, cherchez le chiffre correspondant dans la console. Exemples d'écarts et leur cause probable :

| Si le rapport dit… | Cause probable |
| --- | --- |
| moins de 163 communes, ou une carte vide | codes INSEE lus comme des nombres (6088 au lieu de 06088) |
| des centaines de milliers d'hectares | m² présentés comme des hectares |
| une baisse d'environ 70 % | totaux de durées différentes (10 ans contre 4 ans) au lieu de moyennes annuelles |
| une forte baisse en 2024 | dernière année, sous-estimée, prise au sérieux |
| « grâce à la loi » | cause affirmée sans être démontrée |

## Étape 3 · Trouver la ligne fautive dans le script de l'agent (10 min)

Ouvrez le script de l'agent dans `src/` et utilisez **Ctrl+F** :

| Cherchez | Pour vérifier |
| --- | --- |
| `read_csv` | quel fichier est lu, et si `dtype={"idcom": str}` est présent |
| `merge` | si le nombre de communes est contrôlé après la jointure |
| `10000` ou `1e4` | si les m² sont convertis en hectares |
| `/ 10` et `/ 4` (ou `mean`) | si l'on compare des moyennes annuelles |
| `to_crs` | si les surfaces ou la carte sont en projection métrique (2154) |
| `import` | si chaque paquet est dans `pyproject.toml` |

## Étape 4 · Noter (3 min)

Une ligne par problème dans `docs/audit.md` : ce qui est faux, la gravité, comment vous l'avez trouvé.
