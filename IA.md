# Journal IA

Règle d'or : je dois pouvoir expliquer chaque ligne que je commite.

Une entrée par usage en zone orange (et par usage notable en zone verte).

| Date | TP | Outil | Prompt (résumé) | Gardé | Modifié ou rejeté, et pourquoi | Vérifié par |
|---|---|---|---|---|---|---|
| 2026-12-14 | TP1 | ChatGPT | Comprendre et corriger l'erreur W292 détectée par Ruff | Explication de l'erreur et commandes de correction | Aucun changement de la logique métier | Ruff et pytest |
| 2026-12-14 | TP2 | ChatGPT | Comprendre la validation des e-mails et les méthodes spéciales en Python | Explications et suggestions de code concernant les expressions régulières, `@property`, `__eq__` et `__hash__` | Comparaison des suggestions avec le contrat métier de la classe Client | Tests unitaires à confirmer |
| 2026-12-14 | TP2 | ChatGPT | Comprendre le fonctionnement du panier et la gestion des quantités | Explications et exemples de code sur les dictionnaires, le cumul des quantités et la vérification du stock | Conservation de la distinction entre vérification et réservation du stock | Tests unitaires à confirmer |
| 2026-12-14 | TP2 | ChatGPT | Comprendre le cycle de vie d'une commande | Explications sur Enum, dataclass, les transitions d'état et suggestions de tests | Conservation du modèle de commande fourni dans le support du TP | Tests unitaires à confirmer |
| 2026-12-14 | TP2 | ChatGPT | Modélise les produits et les paiements de SoukConnect en Python orienté objet | Distinction entre les produits et les moyens de paiement | Rejet du modèle proposé pour l'audit en raison des défauts de conception identifiés | Analyse statique et comparaison avec les principes SOLID |
| 2026-12-19 | TP4 | ChatGPT | Comprendre les piles et les files chaînées | Explications et code des structures LIFO et FIFO | Adaptation aux conventions du projet | pytest |
| 2026-12-19 | TP4 | ChatGPT | Implémenter le pattern Command avec deux piles | Code et explications sur l'annulation et le rétablissement | Déplacement des actions entre les piles uniquement après leur réussite | pytest |
| 2026-12-19 | TP4 | ChatGPT | Comprendre l'indexation du catalogue par SKU | Utilisation des dictionnaires et des ensembles | Conservation des règles métier existantes | pytest |
| 2026-12-19 | TP4 | ChatGPT | Résoudre les erreurs Ruff N818 et N999 | Correction du nom du fichier et exceptions ciblées aux règles Ruff | Conservation des noms de classes imposés par le TP | Ruff |
| 2026-12-19 | TP4 | ChatGPT | Résoudre un problème d'importation circulaire | Utilisation de TYPE_CHECKING | Conservation des annotations sans imports circulaires | pytest |
| 2026-12-19 | TP4 | ChatGPT | Interpréter les mesures de performance | Comparaison des temps expérimentaux et des complexités théoriques | Utilisation des mesures obtenues localement | Script mesure_tp4.py |
| 2026-12-21 | TP6 | pytest-cov | Mesure initiale de couverture du projet. | Configuration pytest-cov et rapport HTML. | Mesure réalisée avant le kata des codes promo. | 137 passed ; couverture 93.30 % ; seuil 80 % atteint. |

## Audit du code généré par l'IA — TP2

### Prompt

« Modélise les produits et les paiements de SoukConnect en Python orienté objet. »

### Défauts identifiés

- Héritage excessif sur quatre niveaux.
- Utilisation systématique des getters et setters sans validation.
- Classe GestionnaireBoutique regroupant plusieurs responsabilités.
- Utilisation de isinstance au lieu du polymorphisme.
- Noms de variables peu significatifs : data et manager.
- Utilisation du type float pour les montants monétaires.

### Améliorations proposées

- Simplifier la hiérarchie des classes et privilégier la composition.
- Protéger les invariants métier par l'encapsulation.
- Respecter le principe de responsabilité unique (SRP).
- Utiliser le polymorphisme pour les différents moyens de paiement.
- Respecter le principe ouvert/fermé (OCP).
- Choisir des noms de variables explicites.
- Utiliser Decimal pour garantir la précision des calculs monétaires.

### Conclusion

Cet audit montre l'importance de vérifier la qualité du code proposé
par une intelligence artificielle avant de l'intégrer dans un projet.

Une conception orientée objet doit privilégier la simplicité,
la lisibilité, la maintenabilité et le respect des règles métier.