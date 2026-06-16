# Lessons Learned

## Sprint 0

### Ce qui a bien fonctionné
- Structuration initiale rapide des documents de gouvernance.
- Alignement fort avec ISDF v4.2 CTO strict.

### Ce qui a mal fonctionné
- Le dossier de suivi continu n’était pas inclus dans la première itération.

### Erreurs
- Risque initial de documentation incomplète sur la traçabilité historique.

### Améliorations possibles
- Ajouter une checklist de fin de sprint directement dans sprint.md.
- Vérifier systématiquement la présence de tous les documents obligatoires avant clôture.

### Bonnes pratiques découvertes
- Journaliser explicitement AJOUTER, MODIFIER, DEPRECIER dans chaque document.
- Conserver toutes les décisions, y compris les options écartées.

## Sprint 1 - Point de cadrage du 2026-06-12

### Ce qui a bien fonctionné
- La vérification par test étroit a permis de corriger la perception de l'avancement sans toucher au code métier.
- Le cadre documentaire existant était suffisamment structuré pour recevoir un addendum sans réécriture complète.

### Ce qui a mal fonctionné
- La progression documentée du Sprint 1 ne reflétait plus précisément l'état réel du module customers.

### Erreurs
- Le comportement 1 était encore décrit à certains endroits comme restant à implémenter alors que le test passait déjà.

### Améliorations possibles
- Revalider systématiquement le dernier comportement marqué "en cours" avant toute mise à jour de progression.
- Ajouter une position actuelle visible dans les documents de pilotage dès l'ouverture d'un sprint.

### Bonnes pratiques découvertes
- Un project walkthrough réduit les ambiguïtés avant d'ouvrir un nouveau comportement métier.
- Une Definition of Done visible évite de confondre "test vert" et "fonctionnalité terminée".

### Maintenance incrémentale - 2026-06-12
- SECTION À AJOUTER: `Sprint 1 - Point de cadrage du 2026-06-12`.
- SECTION À MODIFIER: Les apprentissages Sprint 1 sont complétés sans supprimer les notes Sprint 0.
- SECTION À DÉPRÉCIER: Aucune.

## Sprint 1 - Réinitialisation du 2026-06-12

### Ce qui a bien fonctionné
- La suppression demandée a pu être effectuée proprement car les dépendances du test et du service étaient très limitées.

### Ce qui a mal fonctionné
- Le dépôt et la narration documentaire ont changé de direction rapidement sur un incrément encore jeune.

### Erreurs
- Un comportement présenté comme redémarrable facilement peut créer une ambiguïté si sa présence réelle dans le dépôt n'est pas régulièrement revalidée.

### Améliorations possibles
- Avant d'ouvrir un comportement, expliciter si l'objectif est de conserver l'historique d'un essai ou de l'annuler complètement dans le code.

### Bonnes pratiques découvertes
- Réinitialiser un sprint proprement exige de déprécier l'état documentaire précédent, pas de l'effacer.

### Maintenance incrémentale - 2026-06-12
- SECTION À AJOUTER: `Sprint 1 - Réinitialisation du 2026-06-12`.
- SECTION À MODIFIER: Les enseignements Sprint 1 sont complétés avec la décision de redémarrage.
- SECTION À DÉPRÉCIER: Aucune.
