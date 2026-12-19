# Prédictions · TP4

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | Pile (LIFO) | Dépiler le dernier élément | O(1) amorti |
| Préparer les commandes dans l'ordre d'arrivée | File (FIFO) | Défiler le premier élément | O(1) |
| Retrouver un produit par sa référence (SKU) | Table de hachage (dict) | Recherche par clé | O(1) en moyenne |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | Liste Python | Suppression en tête | O(n) |

## Prédiction

Si la recherche linéaire prend 1 unité pour 1 000 produits,elle prendra approximativement 100 unités pour 100 000 produits,car sa complexité est O(n).


## Résultats expérimentaux

| n | Linéaire (ms) | Index (ms) | pop(0) (ms) | popleft (ms) |
|---:|---:|---:|---:|---:|
| 1 000 | 0.04035 | 0.00008 | 0.06780 | 0.02980 |
| 10 000 | 0.40640 | 0.00009 | 108.69020 | 0.36120 |
   100000 |       7.27909 |       0.00008 |   31359.99240 |   14.47700

## Interprétation

- La recherche linéaire augmente d'un facteur 10,07,
  conformément à sa complexité O(n).
- La recherche par index reste presque constante,
  conformément à sa complexité O(1) en moyenne.
- Le vidage d'une liste avec pop(0) présente une forte
  augmentation du temps d'exécution. Sa complexité
  théorique est O(n²).
- Le vidage d'une deque augmente d'un facteur 12,12,
  ce qui reste proche du comportement linéaire O(n).

## Conclusion

Les résultats montrent l'importance du choix des structures
de données pour améliorer les performances de SoukConnect.
Les tables de hachage et les deque sont particulièrement
adaptées à la recherche par référence et à la gestion des files.
