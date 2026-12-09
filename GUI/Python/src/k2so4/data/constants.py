"""Constantes et masses molaires issues de la feuille `Constantes` du classeur."""
from dataclasses import dataclass

@dataclass(frozen=True)
class MolecularWeights:
    water: float = 18.0153
    kcl: float = 74.55
    k2so4: float = 174.26
    mgcl2: float = 95.21
    schoenite: float = 402.7218  # valeur saisie dans le modèle DWSIM du groupe

MW = MolecularWeights()

# Coefficients stœchiométriques de la réaction globale :
# Schoénite + 2 KCl -> 2 K2SO4 + MgCl2 + 6 H2O
STOICHIOMETRY = {
    "schoenite": -1.0,
    "kcl": -2.0,
    "k2so4": 2.0,
    "mgcl2": 1.0,
    "water": 6.0,
}

# Cas de base provenant de la feuille Constantes.
BASE_FEEDS_KG_H = {
    "schoenite": 100.0,
    "kcl": 37.0,
    "water": 44.1,
}

BASE_RECYCLE_FRACTION = 0.50

# Références DWSIM issues de la feuille Resume.
# Ce sont des valeurs relevées manuellement dans des captures, pas un export natif.
DWSIM_BASE_CASE = {
    "schoenite_conversion_pct": 99.9354153958007,
    "k2so4_product_kg_h": 86.48893231199999,
    "purge_kg_h": 94.61959746343696,
    "mgcl2_in_purge_wt_pct": 24.973512846944658,
    "mother_liquor_kg_h": 189.23919492687392,
    "overall_balance_error_pct": 0.004709980914939193,
}
