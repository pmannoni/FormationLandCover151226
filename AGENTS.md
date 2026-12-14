# Conventions du projet (UMR ESPACE)

## Structure
- data/ : données brutes, ne jamais modifier ni supprimer
- src/ : scripts ; outputs/ : résultats ; docs/ : question, audit, méthodes

## Code
- Python 3.12, pandas, geopandas, matplotlib
- Commentaires et messages en français
- Chemins relatifs via pathlib, jamais de chemins absolus

## Environnement
- Projet géré avec uv
- Ajouter toute dépendance avec `uv add`, jamais avec `pip install`

## Méthode
- Ne jamais inventer de source, DOI ou URL
- Signaler toute hypothèse faite sur les données
