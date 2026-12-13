---
type: evenement
type_evenement: evenement-corrige
notion: "[[Message Batch]]"
corrige: "[[2026-12-10 Message Batch modifiée]]"
absorbee_par:
date_evenement: 2026-12-10
fourchette_debut:
fourchette_fin:
date_constat: 2026-12-13
semaine: 2026-S50
---

# 2026-12-10 Message Batch corrigée

L'événement « 2026-12-10 Message Batch modifiée » décrivait les traces d'un Message Batch avec un nom absent de la preuve. Le fait exact : les requêtes d'un Message Batch émettent, quand l'API les traite, des spans `anthropic.messages.create`. Avec l'option Full content, ces spans incluent les consignes et les réponses ; un en-tête traceparent dont l'indicateur d'échantillonnage est désactivé permet de les couper pour un lot.

## Avant, après
- Avant : non précisé
- Après : Message Batch émet des spans `anthropic.messages.create` lors du traitement de ses requêtes, stade non précisé

## Preuves
prouve_par:: [Claude Platform release notes - Claude Platform Docs](https://platform.claude.com/docs/en/release-notes/overview) · page datée du 2026-12-10 (entrée l. 75 à 81)
prouve_par:: `data/snapshots/2026-S50/notes-platform.md`
