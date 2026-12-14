---
name: carte-communes
description: Produit une carte communale aux normes du labo. Utiliser quand l'utilisateur demande une carte, une cartographie ou une représentation spatiale par commune.
---

# Carte communale aux normes du labo

1. Reprojeter en Lambert 93 (EPSG:2154) avant tout calcul ou affichage.
2. Carte choroplèthe : discrétisation en 5 classes par quantiles, palette séquentielle à une seule teinte.
3. Toujours afficher : titre, légende avec unité, échelle, flèche du nord, source et date des données.
4. Les communes sans donnée apparaissent en gris clair et la légende le dit.
5. Exporter en PNG à 300 dpi dans `outputs/`, avec un nom qui décrit la carte.
