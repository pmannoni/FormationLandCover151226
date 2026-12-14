# Modèles de skills

Ces dossiers sont des **modèles**, rangés dans `docs/` pour qu'ils ne soient pas actifs pendant les blocs 1 et 2.

Pour activer une skill, copiez son dossier dans `.github/skills/` :

```
.github/skills/verif-analyse/SKILL.md
```

Règles :
- un dossier par skill, nom en minuscules avec des tirets ;
- le fichier s'appelle exactement `SKILL.md` ;
- l'en-tête contient `name` (identique au nom du dossier) et `description` (ce que fait la skill et quand l'utiliser) : c'est la description qui décide quand l'agent charge la skill.

Dans PyCharm : Settings → GitHub Copilot → Chat → Agent, activer les Skills. Les skills ne fonctionnent qu'en mode Agent.
