# FormationLandCover151226

Projet support de la formation interne « IA pour la recherche #2 : déléguer et vérifier » (UMR 7300 ESPACE, IMREDD, 15 décembre 2026).

Fil rouge : la consommation d'espaces naturels, agricoles et forestiers (NAF) dans les Alpes-Maritimes depuis 2011.

## Avant la séance

1. Installer PyCharm 2025.3 ou plus récent, avec le plugin GitHub Copilot à jour et un compte Copilot actif.
2. Installer uv : https://docs.astral.sh/uv/getting-started/installation/
3. Cloner ce dépôt, puis l'ouvrir dans PyCharm. Pour créer l'environnement : Settings → Python Interpreter → Add Interpreter → uv, et **choisir Python 3.12** dans la liste des versions (pas la plus récente : certains paquets n'existent pas encore précompilés pour elle). Si la liste des versions affiche « Nothing to show », Python 3.12 n'est pas installé : dans le terminal de PyCharm, lancer `uv python install 3.12` puis `uv sync`, et choisir ensuite l'environnement uv existant (`.venv` du projet).
4. Dans la console Python du projet, taper :

   ```python
   import pandas, geopandas
   ```

   Aucune erreur ne doit s'afficher. En cas de problème, écrire au formateur avant la séance.

## Contenu

- `data/` : les données (voir `data/SOURCES.md`). Ne pas modifier.
- `docs/` : `prompts.md` (les prompts à copier pendant la séance), `question.md` (bloc 1), `audit.md` (bloc 3), `methods.md`.
- `audit/` : outils de l'audit du bloc 3 (`reference.py` et mode d'emploi), à n'ouvrir qu'au bloc 3.
- `docs/skills/` : modèles de skills, à copier dans `.github/skills/` au bloc 3.
- `src/`, `outputs/` : vides, remplis pendant la séance.
- `AGENTS.md` : conventions lues automatiquement par l'agent Copilot.

Contact : pierre-alain.mannoni@univ-cotedazur.fr
