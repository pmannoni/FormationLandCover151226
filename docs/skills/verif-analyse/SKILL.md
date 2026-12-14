---
name: verif-analyse
description: Vérifie une analyse de données géographiques avant qu'on s'en serve ou qu'on la publie. Utiliser quand l'utilisateur demande de vérifier, contrôler, auditer ou relire une analyse, un script, un graphique, une carte ou un rapport produits dans ce projet.
---

# Vérifier une analyse

Ne modifie aucun fichier. Écris le résultat dans `docs/verification.md`.

Pour chaque point, indique : OK, PROBLÈME ou NON VÉRIFIABLE, avec la preuve (ligne de code, valeur, nombre de lignes).

1. **Fichier source** : quel fichier de `data/` est lu, et couvre-t-il la bonne période ?
2. **Codes INSEE** : la colonne `idcom` est-elle lue comme du texte ? Combien de communes restent après chaque filtre et chaque jointure ? Pour les Alpes-Maritimes, on en attend 163.
3. **Unités** : quelle unité est supposée pour les surfaces ? Est-elle cohérente avec `surfcom2025` (en m²) ?
4. **Périodes** : les comparaisons portent-elles sur des moyennes annuelles, et non sur des totaux de durées différentes ?
5. **Projection** : toute surface ou distance est-elle calculée dans une projection métrique (EPSG:2154) ?
6. **Dépendances** : chaque paquet importé figure-t-il dans `pyproject.toml` ?
7. **Rapport** : chaque chiffre de `outputs/rapport.md` est-il produit par une ligne de code identifiable ? Repérer toute affirmation causale non démontrée.

<!-- À compléter : ajoutez ici les deux erreurs que vous avez trouvées pendant votre audit. -->
8. 
9. 
