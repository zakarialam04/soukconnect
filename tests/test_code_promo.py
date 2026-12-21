from datetime import date
from decimal import Decimal

from soukconnect.code_promo import CodePromo

AUJOURD_HUI = date(2026, 3, 15)


def test_remise_de_10_pourcent_sur_200_dh():
    assert CodePromo("BIENVENUE", 10).remise(
        Decimal("200"), AUJOURD_HUI
    ) == Decimal("20.00")

def test_la_remise_est_arrondie_au_centime():
    assert CodePromo("BIENVENUE", 10).remise(
        Decimal("149.95"), AUJOURD_HUI
    ) == Decimal("15.00")

def test_le_code_est_normalise_en_majuscules():
    assert CodePromo("  ramadan15 ", 15).code == "RAMADAN15"