# Progress

## Sprint 0 - Mise en place du cadre

### Objectif
- Installer un cadre documentaire et de gouvernance complet avant implémentation.

### Réalisé
- Documents obligatoires ISDF créés.
- Politique d’anti-écrasement et de mise à jour incrémentale ajoutée.
- Dossier de suivi continu complété avec changelog/progress/lessons learned.

### Reste à faire
- Lancer Sprint 1 avec le premier test rouge atomique.
- Définir précisément le périmètre du comportement "créer client".

### Blocages
- Aucun blocage technique identifié.
- Dépendance à la validation utilisateur pour le scénario métier exact de Sprint 1.

### Prochaine étape
- Produire le lot "Analyse + Test à implémenter" pour Sprint 1.

## Sprint 1 - Démarrage

### Objectif
- Lancer le premier incrément TDD: création client avec email valide.

### Réalisé
- Périmètre atomique du comportement 1 défini.
- Préparation du test rouge côté backend.
- Test rouge exécuté et échec attendu confirmé (module service non implémenté).
- Correctif de configuration pytest appliqué (`backend/pytest.ini`).
- Exécution `pytest -q` validée au vert sur le comportement 1.

### Reste à faire
- Écrire l’implémentation minimale de `create_customer`.
- Passer le test au vert.
- Lancer la review IA du comportement 1.

### Blocages
- Aucun blocage technique identifié à ce stade.

### Prochaine étape
- Lancer le comportement 2: refuser un email invalide (nouveau test rouge).

## Mise à jour de cadrage - 2026-06-12

### Objectif
- Intégrer Addendum A pour rendre la trajectoire produit et la position actuelle immédiatement lisibles.

### Réalisé
- Ajout d'un project walkthrough dans la documentation d'architecture.
- Ajout d'une roadmap de construction et d'une position actuelle explicite dans la documentation sprint.
- Ajout d'un cadre "Pourquoi ce test ?" dans la stratégie de test.
- Vérification exécutée : le test `test_create_customer_with_valid_email_returns_customer_payload` passe bien aujourd'hui.
- Rectification documentaire : le comportement 1 est effectivement implémenté et validé, il ne reste donc plus à l'implémenter.

### Reste à faire
- Écrire le prochain test rouge sur le refus d'email invalide.
- Définir ensuite la règle d'unicité email.
- Préparer la consultation client après stabilisation des validations.

### Blocages
- Aucun blocage technique identifié.

### Prochaine étape
- Ouvrir le comportement 2 avec justification métier et test rouge dédié.

### Maintenance incrémentale - 2026-06-12
- SECTION À AJOUTER: `Mise à jour de cadrage - 2026-06-12`.
- SECTION À MODIFIER: Le statut réel du Sprint 1 est clarifié par une entrée de rectification au lieu d'écraser l'historique.
- SECTION À DÉPRÉCIER: Aucune.

## Réinitialisation du Sprint 1 - 2026-06-12

### Objectif
- Reprendre Sprint 1 depuis le début en retirant le test et l'implémentation du premier comportement.

### Réalisé
- Suppression volontaire du test de création client valide.
- Suppression volontaire de l'implémentation `backend/app/modules/customers/service.py`.
- Retour du sprint à un état pré-test et pré-implémentation pour le comportement 1.

### Reste à faire
- Refaire l'analyse du comportement "créer un client valide".
- Réécrire le test rouge initial.
- Réimplémenter ensuite la version minimale du service.

### Blocages
- Aucun blocage technique identifié.

### Prochaine étape
- Produire le nouveau lot d'analyse Sprint 1 puis réécrire le test rouge du comportement 1.

### Maintenance incrémentale - 2026-06-12
- SECTION À AJOUTER: `Réinitialisation du Sprint 1 - 2026-06-12`.
- SECTION À MODIFIER: L'état d'avancement courant du Sprint 1 revient explicitement au démarrage.
- SECTION À DÉPRÉCIER: La lecture précédente du comportement 1 comme validé dans l'état courant.

## Reprise opérationnelle du Sprint 1 - 2026-06-12

### Objectif
- Repartir du comportement 1 avec une analyse explicite et un nouveau test rouge.

### Réalisé
- Analyse de redémarrage du comportement "créer un client valide" ajoutée.
- Nouveau test rouge recréé pour le module customers.
- Nettoyage du fichier `service.py` résiduel pour garantir un vrai départ depuis zéro.

### Reste à faire
- Exécuter le test rouge et confirmer l'échec attendu.
- Laisser ensuite l'utilisateur écrire l'implémentation minimale de `create_customer`.

### Blocages
- Aucun blocage technique identifié.

### Prochaine étape
- Lancer `pytest` sur le test Sprint 1 pour valider la phase rouge.

### Maintenance incrémentale - 2026-06-12
- SECTION À AJOUTER: `Reprise opérationnelle du Sprint 1 - 2026-06-12`.
- SECTION À MODIFIER: Le sprint ne se limite plus à un état réinitialisé; il est relancé avec analyse et test rouge.
- SECTION À DÉPRÉCIER: Le statut "aucun test actif" comme état courant.

## Validation rouge du Sprint 1 - 2026-06-12

### Objectif
- Confirmer que le sprint relancé est bien revenu en phase rouge TDD.

### Réalisé
- Exécution du test `test_create_customer_with_valid_email_returns_customer_payload`.
- Échec attendu confirmé sur l'absence de `app.modules.customers.service`.

### Reste à faire
- L'utilisateur doit créer `backend/app/modules/customers/service.py`.
- L'utilisateur doit implémenter `create_customer` au niveau minimal pour faire passer le test.

### Blocages
- Aucun blocage technique; seulement le travail d'implémentation à faire.

### Prochaine étape
- Passer à l'implémentation minimale du service puis relancer le même test.

### Maintenance incrémentale - 2026-06-12
- SECTION À AJOUTER: `Validation rouge du Sprint 1 - 2026-06-12`.
- SECTION À MODIFIER: La reprise opérationnelle est désormais validée par exécution effective du test rouge.
- SECTION À DÉPRÉCIER: Aucune.
