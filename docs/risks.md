# Risks

## Risques techniques
1. Dérive de responsabilités entre `api/`, `core/`, `modules/`.
2. Couverture de tests insuffisante sur règles critiques.
3. Dette technique due à implémentations rapides hors pipeline.

## Risques produit
1. MVP trop large pour cadence incrémentale.
2. Règles métier implicites non formalisées en tests.
3. Incohérences UX entre frontend et validations backend.

## Dette technique à surveiller
- Duplication de logique de validation.
- Exceptions métier non standardisées.
- Tests trop couplés à l’implémentation.

## Mitigations
- Revue architecture à chaque fin de sprint.
- Score qualité obligatoire (/50).
- Capitalisation systématique des patterns réutilisables init-saas.

## Traçabilité du registre des risques
- Les risques clos restent dans l’historique avec statut "clos".
- Les risques atténués ne sont pas supprimés; la mitigation est datée.
- Toute évolution indique: AJOUTER, MODIFIER, DEPRECIER.

## Journal des évolutions risques

### 2026-06-11 - Sprint 0
- AJOUTER: Registre de risques techniques et produit initial.
- MODIFIER: Aucune section modifiée à ce stade.
- DEPRECIER: Aucune section dépréciée à ce stade.

## Risque de pilotage ajouté - 2026-06-12
- Risque: perte de vision globale du projet malgré la présence des documents de détail.
- Impact: confusion sur l'état réel d'avancement, séquencement fragile des tests et mauvaise compréhension utilisateur.
- Mitigation: walkthrough obligatoire, position actuelle visible, justification explicite de chaque test et DoD partagée.

### Maintenance incrémentale - 2026-06-12
- SECTION À AJOUTER: `Risque de pilotage ajouté - 2026-06-12`.
- SECTION À MODIFIER: Aucune section existante modifiée.
- SECTION À DÉPRÉCIER: Aucune.

## Journal des évolutions risques

### 2026-06-12 - Sprint 1
- AJOUTER: Risque de perte de vision globale et mitigation documentaire associée.
- MODIFIER: Aucune section existante modifiée.
- DEPRECIER: Aucune section dépréciée à ce stade.
