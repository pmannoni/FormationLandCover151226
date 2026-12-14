# Audit du travail de l'agent

| Erreur trouvée | Gravité (faible / moyenne / forte) | Comment je l'ai trouvée |
| --- | --- | --- |
| Exemple : idcom lu comme un nombre, 0 commune après la jointure | forte | df["idcom"].head() affiche 6088 au lieu de 06088 |
|  |  |  |
