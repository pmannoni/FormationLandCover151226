# Prompts de la séance

Copiez chaque prompt dans Copilot Chat au moment indiqué.

## 1a · Reformuler (mode Ask)

```text
Je travaille sur l'artificialisation des sols dans les Alpes-Maritimes. Ma question de départ est floue : la loi Climat et résilience a-t-elle changé quelque chose ?
Propose 3 questions de recherche testables avec les données du Cerema sur la consommation d'espaces naturels, agricoles et forestiers (par commune, flux annuels du 1er janvier 2011 au 1er janvier 2025, ventilés par destination : habitat, activité, mixte, infrastructures, inconnu).
Pour chacune : l'hypothèse, la variable mesurée, la comparaison à faire, et ce qui pourrait fausser le résultat.
```

## 1b · Comparer (mode Ask)

Relancez exactement le prompt 1a avec un autre modèle (sélecteur de modèles), puis comparez avec votre voisin.

## 1c · Contradicteur (mode Ask)

Remplacez `[coller la question]` par la question que vous retenez.

```text
Joue le rôle d'un relecteur sceptique. Voici la question que je retiens : [coller la question].
Liste les 5 objections les plus sérieuses (confusion entre causes, biais de mesure, effets de période, limites des données) et, pour chacune, ce qu'il faudrait faire pour y répondre.
Ne propose pas de nouvelles questions.
```

## 2b · Planifier (agent Plan)

```text
Lis docs/question.md et AGENTS.md.
Propose un plan d'analyse en étapes pour répondre à la question avec les fichiers de data/ : chargement, contrôles, calculs, un graphique, une carte des communes, et un court rapport dans outputs/rapport.md.
N'écris pas encore de code.
```

## 2d · Exécuter (mode Agent)

```text
Exécute le plan validé. Demande avant d'installer quoi que ce soit.
```
