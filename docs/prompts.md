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

## 1c bis · Positionner (de préférence avec un outil qui interroge la littérature)

Remplacez `[coller la question et le protocole retenus]`. Vérifiez chaque DOI cité.

```text
Tu es rapporteur pour une revue de premier rang en géographie ou en aménagement (Landscape and Urban Planning, Land Use Policy, Environment and Planning B). Ton rôle est de trouver les raisons de rejeter ce projet.
Projet : [coller la question et le protocole retenus].
1. État de l'art : cite uniquement des travaux trouvés dans une base bibliographique, avec leur DOI, et dis en une phrase ce que chacun fait déjà. Sans accès à une base, dis-le et ne cite rien.
2. Nouveauté : qu'est-ce qui serait réellement nouveau, et qu'est-ce qui ne serait qu'une application locale d'une méthode connue ?
3. Verdict : rejet, révisions majeures ou acceptation, avec les trois objections principales.
4. Pour viser le haut rang : quelles données, quelle stratégie d'identification causale, quelle échelle de comparaison, quelle contribution théorique ?
Sépare ce qui vient de sources vérifiables de ce qui relève de ton jugement.
```

## 2b · Planifier (agent Plan)

```text
Lis docs/question.md et AGENTS.md.
Propose un plan d'analyse en étapes pour répondre à la question avec les fichiers de data/ : chargement, contrôles, calculs, un graphique, une carte des communes, et un court rapport dans outputs/rapport.md.
N'écris pas encore de code.
```

## 2c · Corriger le plan

Sous le plan, cliquez sur **Update** et écrivez vos corrections. Relisez le plan révisé.

## 2d · Exécuter (mode Agent)

Cliquez sur **Implement** sous le plan validé, ou passez en mode Agent et collez :

```text
Exécute le plan validé. Demande avant d'installer quoi que ce soit.
```

## 3c · Proposer des règles pour la skill (mode Agent, optionnel)

Consigne de base : écrire vous-même les lignes 8 et 9 de votre SKILL.md à partir de `docs/audit.md`. Raccourci autorisé : faire proposer les règles, puis les relire, en garder deux et les corriger.

```text
Lis docs/audit.md. Pour chaque erreur, propose une règle générale à ajouter en fin de .github/skills/verif-analyse/SKILL.md, formulée comme un ordre. Ne modifie pas le fichier : montre-moi d'abord les règles.
```

## 3d · État de l'art avec Consensus (mode Agent, serveur MCP Consensus connecté)

Deux exigences rendent le résultat vérifiable : **le DOI et son URL pour chaque référence**, et **le format de sortie en tableau**. Ouvrez ensuite au moins deux DOI et contrôlez que l'article dit bien ce que l'agent résume.

```text
Utilise l'outil Consensus. Tu es rapporteur pour une revue de géographie/aménagement.

Projet : la consommation annuelle d'ENAF dans les Alpes-Maritimes a-t-elle diminué après la loi Climat et Résilience (comparaison 2011-2020 vs 2022-2024, 2021 en transition) ?

Exigences:
- N'utiliser que des références trouvées dans des bases bibliographiques académiques.
- 8 à 12 références maximum.
- Pour chaque référence, fournir impérativement: DOI + URL DOI (https://doi.org/...), et indiquer "DOI non trouvé" si absent.
- Ne rien inventer. Si information absente: "non trouvé".

Sortie attendue (tableau):
Auteurs | Année | Titre | Revue | DOI | URL DOI | Question | Méthode | Échelle | Résultat principal | Limite

Puis:
1) Ce qui est déjà connu dans la littérature (synthèse courte).
2) Ce qui serait réellement nouveau dans ce projet (vs simple application locale).
3) 3 objections majeures d'un rapporteur.
4) 3 améliorations méthodologiques prioritaires, concrètes et réalisables avec données françaises.
```
