---
type: fonction
nom: "connector requests"
alias: ["Connectors API"]
stade: beta
publication: retenu
verifie_le: 2026-12-12
---

# connector requests

## En clair
En bêta depuis le 9 décembre 2026, pour les organisations Claude Enterprise. Les administrateurs peuvent traiter les demandes de connecteurs et obtenir la liste des connecteurs de leur organisation par l'Admin API, au moyen de la Connectors API. Les approbations, refus et blocages faits avec une clé Admin API Enterprise sont consignés dans l'Activity Feed.

## Exemple
Le service informatique d'une entreprise sous Claude Enterprise traite les demandes de connecteurs depuis son propre outil interne, par l'Admin API, et y affiche la liste des connecteurs de l'organisation. L'équipe conformité, avec une Compliance Access Key qui porte la permission `read:compliance_org_data`, relit ces connecteurs et ces demandes, puis retrouve chaque approbation ou refus dans l'Activity Feed.

## Liens
fait_partie_de:: [[Claude Platform]]

## Biographie
a_vecu:: [[2026-12-09 connector requests passée en bêta]]

## Sources
- [Changelog | Claude by Anthropic](https://claude.com/changelog) · lu le 2026-12-12
- [Claude Platform release notes - Claude Platform Docs](https://platform.claude.com/docs/en/release-notes/overview) · lu le 2026-12-12
