---
type: fonction
nom: "Auto mode for custom tools"
alias: ["permission policies"]
stade: beta
publication: retenu
verifie_le: 2026-12-12
---

# Auto mode for custom tools

## En clair
En bêta depuis le 9 décembre 2026. Dans Claude Managed Agents, chaque outil qu'un développeur a créé lui-même peut désormais recevoir une règle d'autorisation : avec `auto`, le serveur vérifie chaque appel ; avec `always_ask`, on approuve soi-même chaque appel. L'application n'exécute ensuite que les appels autorisés ; les critères de vérification du mode `auto`, les surfaces et les offres ne sont pas précisés.

## Exemple
Une équipe construit avec Claude Managed Agents un agent qui ouvre des tickets dans son outil interne de suivi. Elle donne à cet outil la règle `always_ask` pour valider chaque ticket avant sa création, ou `auto` pour confier la vérification de chaque appel au serveur ; dans les deux cas, son application ne lance que les appels autorisés. Un outil sans règle apparaît désormais avec `always_allow` dans les réponses de l'API.

## Liens
fait_partie_de:: [[Claude Managed Agents]]
fait_partie_de:: [[Claude Platform]]

## Biographie
a_vecu:: [[2026-12-09 Auto mode for custom tools passée en bêta]]

## Sources
- [Changelog | Claude by Anthropic](https://claude.com/changelog) · lu le 2026-12-12
- [Claude Platform release notes - Claude Platform Docs](https://platform.claude.com/docs/en/release-notes/overview) · lu le 2026-12-12
