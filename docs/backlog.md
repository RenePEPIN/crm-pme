# Backlog

## Priorité P0
1. Module Clients: création client.
2. Validation email et unicité client.
3. Listing clients paginé.
4. Auth + RBAC minimal pour opérations clients.

## Priorité P1
1. Opportunités commerciales (pipeline).
2. Journal d’activités client.
3. Tags et segmentation clients.

## Priorité P2
1. Exports CSV.
2. Tableaux de bord KPI.
3. Automatisations simples (rappels).

## Critères de priorisation
- Valeur métier immédiate.
- Risque technique.
- Réutilisabilité pour init-saas.
- Dépendances inter-modules.

## Règles de maintenance du backlog
- Les items terminés ne sont pas supprimés, ils sont reclassés avec statut.
- Les priorités changées sont journalisées au lieu d’écraser l’état précédent.
- Toute évolution indique: AJOUTER, MODIFIER, DEPRECIER.

## Journal des évolutions backlog

### 2026-06-11 - Sprint 0
- AJOUTER: Priorités P0, P1, P2 initiales.
- MODIFIER: Aucune section modifiée à ce stade.
- DEPRECIER: Aucune section dépréciée à ce stade.

## Statut visible du backlog - 2026-06-12

### P0 - Module Clients
- [✔] Création client valide
- [➡] Validation email invalide
- [ ] Unicité client par email
- [ ] Listing clients paginé
- [ ] Auth + RBAC minimal pour opérations clients

### Maintenance incrémentale - 2026-06-12
- SECTION À AJOUTER: `Statut visible du backlog - 2026-06-12`.
- SECTION À MODIFIER: Le premier item P0 est désormais partiellement consommé et détaillé par statut.
- SECTION À DÉPRÉCIER: Aucune.

## Journal des évolutions backlog

### 2026-06-12 - Sprint 1
- AJOUTER: Statut visible du backlog P0 pour aligner roadmap et avancement réel.
- MODIFIER: L'item "Module Clients: création client" est précisé comme réalisé pour le chemin nominal valide.
- DEPRECIER: Aucune section dépréciée à ce stade.

## Réalignement backlog - 2026-06-12

### P0 - Module Clients
- [➡] Création client valide
- [ ] Validation email invalide
- [ ] Unicité client par email
- [ ] Listing clients paginé
- [ ] Auth + RBAC minimal pour opérations clients

### Maintenance incrémentale - 2026-06-12
- SECTION À AJOUTER: `Réalignement backlog - 2026-06-12`.
- SECTION À MODIFIER: L'item de création client n'est plus considéré comme réalisé dans l'état actuel du dépôt.
- SECTION À DÉPRÉCIER: Le statut visible précédent qui marquait la création client valide comme terminée.

## Journal des évolutions backlog

### 2026-06-12 - Sprint 1 - Réinitialisation
- AJOUTER: Réalignement du backlog P0 après retrait du test et du service customers.
- MODIFIER: La création client valide repasse en cours.
- DEPRECIER: Le statut backlog qui la considérait comme réalisée.
