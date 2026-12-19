"""Annuler et rétablir les actions du panier."""

from __future__ import annotations

from typing import Protocol

from soukconnect.panier import Panier
from soukconnect.pile import Pile
from soukconnect.produit import Produit, verifier_quantite


class Action(Protocol):
    description: str

    def executer(self) -> None: ...

    def annuler(self) -> None: ...


class AjouterArticle:
    def __init__(self, panier: Panier, produit: Produit, quantite: int = 1):
        self.panier = panier
        self.produit = produit
        self.quantite = quantite
        self.description = f"Ajout de {quantite} × {produit.nom}"

    def executer(self) -> None:
        self.panier.ajouter(self.produit, self.quantite)

    def annuler(self) -> None:
        self.panier.retirer(self.produit, self.quantite)


class RetirerArticle:
    def __init__(self, panier: Panier, produit: Produit):
        self.panier = panier
        self.produit = produit
        self.description = f"Retrait de {produit.nom}"
        self._quantite_retiree = 0

    def executer(self) -> None:
        self._quantite_retiree = self.panier.quantite_de(self.produit)
        self.panier.retirer(self.produit, self._quantite_retiree)

    def annuler(self) -> None:
        self.panier.ajouter(self.produit, self._quantite_retiree)


class ChangerQuantite:
    def __init__(self, panier: Panier, produit: Produit, nouvelle_quantite: int):
        self.panier = panier
        self.produit = produit
        self.nouvelle = nouvelle_quantite
        self.description = f"Quantité de {produit.nom} passée à {nouvelle_quantite}"
        self._ancienne = 0

    def _changer_quantite(self, quantite: int) -> None:
        verifier_quantite(quantite)
        actuelle = self.panier.quantite_de(self.produit)
        difference = quantite - actuelle

        if difference > 0:
            self.panier.ajouter(self.produit, difference)

        elif difference < 0:
            self.panier.retirer(self.produit, -difference)

    def executer(self) -> None:
        self._ancienne = self.panier.quantite_de(self.produit)
        verifier_quantite(self._ancienne)
        self._changer_quantite(self.nouvelle)

    def annuler(self) -> None:
        self._changer_quantite(self._ancienne)


class Historique:
    def __init__(self) -> None:
        self._annulables: Pile[Action] = Pile()
        self._retablissables: Pile[Action] = Pile()

    def executer(self, action: Action) -> None:
        action.executer()
        self._annulables.empiler(action)
        self._retablissables.vider()

    def annuler(self) -> str | None:
        if self._annulables.est_vide():
            return None

        action = self._annulables.sommet()
        action.annuler()
        self._annulables.depiler()
        self._retablissables.empiler(action)

        return action.description

    def retablir(self) -> str | None:
        if self._retablissables.est_vide():
            return None

        action = self._retablissables.sommet()
        action.executer()
        self._retablissables.depiler()
        self._annulables.empiler(action)

        return action.description

    def peut_annuler(self) -> bool:
        return not self._annulables.est_vide()

    def peut_retablir(self) -> bool:
        return not self._retablissables.est_vide()
