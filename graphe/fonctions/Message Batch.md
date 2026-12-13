---
type: fonction
nom: "Message Batch"
alias: []
stade: non précisé
publication: vert
verifie_le: 2026-12-12
---

# Message Batch

## En clair
Stade : non précisé. Depuis le 10 décembre 2026, chaque requête d'un Message Batch laisse une trace de suivi quand l'API la traite, et ces traces contiennent les consignes et les réponses si l'option Full content est active. On peut couper ces traces pour un lot au moment de sa création ; le reste du fonctionnement d'un Message Batch : non précisé.

## Exemple
Une équipe data envoie chaque nuit un gros lot de requêtes pour classer des milliers de tickets clients. Pour que le texte des tickets ne se retrouve pas dans ses traces, elle crée le lot avec un en-tête traceparent dont l'indicateur d'échantillonnage est désactivé.

## Liens
fait_partie_de:: [[Claude Platform]]

## Biographie
a_vecu:: [[2026-12-10 Message Batch modifiée]]
a_vecu:: [[2026-12-10 Message Batch corrigée]]

## Sources
- [Claude Platform release notes - Claude Platform Docs](https://platform.claude.com/docs/en/release-notes/overview) · lu le 2026-12-12
