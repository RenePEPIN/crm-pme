# Changelog

## Format
Chaque entrée doit contenir:
- Date
- Sprint
- AJOUTER
- MODIFIER
- DEPRECIER
- Impact

## 2026-06-11 - Sprint 0
### AJOUTER
- Création des documents de gouvernance ISDF.
- Ajout de la politique de traçabilité continue.
- Ajout de templates de fin de sprint et rapport qualité.

### MODIFIER
- Aucune section modifiée à ce stade.

### DEPRECIER
- Aucune section dépréciée à ce stade.

### Impact
- Le projet devient reconstructible sprint par sprint.
- Les changements sont auditables sans perte d’information.

## 2026-06-11 - Sprint 1
### AJOUTER
- Démarrage opérationnel du Sprint 1.
- Cadrage du premier comportement atomique: création client avec email valide.
- Préparation du test rouge côté module customers.
- Exécution du test rouge avec échec attendu validant la phase TDD rouge.
- Ajout de `backend/pytest.ini` pour stabiliser la résolution des imports (`app.*`) avec la commande `pytest`.

### MODIFIER
- Aucune section modifiée à ce stade.

### DEPRECIER
- Aucune section dépréciée à ce stade.

### Impact
- Passage du cadre théorique à l’exécution réelle en TDD incrémental.
- Exécution des tests fiabilisée quel que soit l’invocateur `pytest`.

## 2026-06-12 - Sprint 1
### AJOUTER
- Adoption documentaire de l'Addendum A dans le cadre de pilotage du projet.
- Ajout d'un project walkthrough produit, d'une roadmap de construction et d'une position actuelle visible.
- Ajout d'une Definition of Done de fonctionnalité et d'un cadre "Pourquoi ce test ?".
- Ajout d'un statut visible du backlog P0 et d'un risque explicite de perte de vision globale.

### MODIFIER
- Rectification de l'état du comportement 1 : la création client valide est déjà implémentée et le test ciblé passe aujourd'hui.

### DEPRECIER
- Aucune section dépréciée à ce stade.

### Impact
- Le projet devient plus lisible pour un développeur junior avant toute nouvelle extension.
- L'écart entre l'état réel du code et l'état perçu dans la documentation est réduit.

## 2026-06-12 - Sprint 1 - Réinitialisation
### AJOUTER
- Suppression volontaire du test de création client valide.
- Suppression volontaire de `backend/app/modules/customers/service.py`.
- Ajout d'entrées de réinitialisation dans les documents de sprint, de progression et de plan de test.

### MODIFIER
- Le statut courant du Sprint 1 revient au point de départ du comportement "création client valide".

### DEPRECIER
- La lecture précédente selon laquelle le comportement 1 était encore présent et validé dans le dépôt.

### Impact
- Le dépôt revient à un état de redémarrage contrôlé pour Sprint 1.
- L'historique de ce qui a été essayé puis retiré reste consultable.

## 2026-06-12 - Sprint 1 - Reprise
### AJOUTER
- Analyse de redémarrage du comportement "création client valide".
- Recréation du test rouge `test_create_customer_with_valid_email_returns_customer_payload`.
- Suppression du fichier `service.py` résiduel pour garantir un état de départ cohérent.

### MODIFIER
- Le statut courant du sprint passe de "réinitialisé" à "relancé en phase rouge".

### DEPRECIER
- Le statut intermédiaire dans lequel aucun test actif n'existait plus.

### Impact
- Sprint 1 redémarre sur une base TDD propre.
- La prochaine action attendue est l'implémentation minimale par l'utilisateur après confirmation du rouge.

## 2026-06-12 - Sprint 1 - Validation rouge
### AJOUTER
- Exécution du test rouge du comportement 1.
- Confirmation de l'échec attendu sur l'absence du module `app.modules.customers.service`.

### MODIFIER
- Le Sprint 1 n'est plus seulement relancé; sa phase rouge est désormais validée par exécution.

### DEPRECIER
- Aucune section dépréciée à ce stade.

### Impact
- La reprise du sprint est techniquement prouvée.
- Le prochain incrément est clairement borné à l'implémentation minimale du service.
