---
type: fonction
nom: "Async tools"
alias: []
stade: disponible
publication: retenu
verifie_le: 2026-12-12
---

# Async tools

## En clair
Disponible depuis le 9 décembre 2026 sur la Messages API de la Claude Platform, et en bêta dans Claude Managed Agents depuis la même date. Quand un outil met du temps à répondre, l'application peut prévenir Claude qu'il tourne encore et lui envoyer le résultat plus tard. Pendant ce temps, Claude continue son travail au lieu d'attendre ; les offres concernées ne sont pas précisées.

## Exemple
L'assistant interne d'un service client demande à un outil maison un relevé de facturation qui prend plusieurs minutes à produire. L'application répond aussitôt que l'outil est en cours (statut `"running"`), Claude poursuit sa réponse au client, puis reçoit le relevé dès qu'il est prêt. Les modèles et plateformes compatibles sont listés dans la documentation d'Anthropic ; ils ne sont pas repris ici.

## Disponibilité par produit
- Claude Platform (Messages API) : disponible, depuis le 2026-12-09
- Claude Managed Agents : bêta, depuis le 2026-12-09

## Liens
fait_partie_de:: [[Claude Platform]]
fait_partie_de:: [[Claude Managed Agents]]

## Biographie
a_vecu:: [[2026-12-09 Async tools généralisée]]
a_vecu:: [[2026-12-09 Async tools disponibilité étendue]]

## Sources
- [Changelog | Claude by Anthropic](https://claude.com/changelog) · lu le 2026-12-12
- [Claude Platform release notes - Claude Platform Docs](https://platform.claude.com/docs/en/release-notes/overview) · lu le 2026-12-12
