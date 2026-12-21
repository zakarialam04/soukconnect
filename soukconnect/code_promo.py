from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from soukconnect.outils import arrondir


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        montant = sous_total * Decimal(self.pourcentage) / Decimal("100")
        return arrondir(montant)

    def __post_init__(self) -> None:
        object.__setattr__(self, "code", self.code.strip().upper())