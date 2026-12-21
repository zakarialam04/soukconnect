# Rapport de mesures · TP5

Binôme : Zakaria LAMKADMI · Date : 21/12/2026 · Machine : processeur ………, mémoire ……… Go, Python 3.…

## 1. Prédictions

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|---|---|---|
| Filtre linéaire d'une fourchette de prix | O(n + k log k) | ≈ 100 unités |
| Recherche dans l'arbre binaire (prix aléatoires) | O(log n + k) en moyenne | ≈ 1,67 unité |
| Liste triée + bisect | O(log n + k) | ≈ 1,67 unité |
| Construction de l'arbre avec des prix distincts déjà triés | O(n²) | Doubler n multiplie le temps par 4 |



## 2. Mesures

Résultats affichés par `python -m mesures.bench_tp5` (médiane de 5 séries).

| n | hauteur de l'arbre | linéaire (ms) | arbre (ms) | bisect (ms) |
|---|---|---|---|---|
| 1 000 | 23 | 0,0925 | 0,0027 | 0,0007 |
| 10 000 | 30 | 0,9773 | 0,0028 | 0,0008 |
| 100 000 | 39 | 8,6647 | 0,0026 | 0,0011 |

![Courbe temps = f(n)](courbe_tp5.png)

## 3. Interprétation

1. Les mesures concordent globalement avec les complexités
   théoriques. Lorsque n passe de 1 000 à 100 000, le temps du
   filtre linéaire est multiplié par 93,67, celui de l'arbre
   par 0,96 et celui de bisect par 1,57.
   Pour l'arbre dégénéré, le doublement de n multiplie le
   temps de construction par 4,08 puis 4,06, ce qui confirme
   la complexité quadratique O(n²).

2. Les écarts entre les estimations et les mesures peuvent
   s'expliquer par les constantes d'exécution, le cache du
   processeur, le ramasse-miettes, le nombre de produits
   trouvés et le coût des comparaisons de Decimal.

3. Pour l'écran « produits entre 100 et 300 DH » de
   SoukConnect, je recommande une liste triée avec bisect
   lorsque le catalogue est peu modifié, car cette méthode
   obtient les meilleurs temps. Cependant, si les insertions
   sont fréquentes, un arbre binaire de recherche équilibré
   est préférable afin de garantir une recherche en
   O(log n + k) et une insertion en O(log n).