from dataclasses import dataclass
from datetime import date
from decimal import Decimal
import re
from soukconnect.outils import arrondir
import re
from soukconnect.exceptions import CodePromoInvalide


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int
    expire_le: date | None = None
    montant_minimum: Decimal = Decimal("0") 

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        if self.expire_le is not None and aujourd_hui > self.expire_le:
            raise CodePromoInvalide("Le code promo est expiré")

        if sous_total < self.montant_minimum:
            raise CodePromoInvalide("Le montant minimum n'est pas atteint")

        montant = sous_total * Decimal(self.pourcentage) / Decimal("100")
        return arrondir(montant)

    def __post_init__(self) -> None:
        object.__setattr__(self, "code", self.code.strip().upper())

    def __post_init__(self) -> None:
        object.__setattr__(self, "code", self.code.strip().upper())

        if not 1 <= self.pourcentage <= 50:
            raise ValueError("Le pourcentage doit être compris entre 1 et 50")

        if not re.fullmatch(r"[A-Z0-9]{4,20}", self.code):
            raise ValueError(
                "Le code doit contenir entre 4 et 20 lettres majuscules ou chiffres"
            )

@dataclass(frozen=True)
class RemiseCodePromo:
    code: CodePromo
    aujourd_hui: date

    def appliquer(self, montant: Decimal) -> Decimal:
        remise = self.code.remise(montant, self.aujourd_hui)
        return arrondir(montant - remise)