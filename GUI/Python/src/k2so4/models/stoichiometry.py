"""Calculs stœchiométriques de la réaction schoénite/KCl."""
from dataclasses import dataclass
from k2so4.data.constants import MW

@dataclass(frozen=True)
class StoichiometricResult:
    schoenite_kmol_h: float
    kcl_kmol_h: float
    extent_kmol_h: float
    limiting_reagent: str
    schoenite_conversion_pct: float
    kcl_conversion_pct: float

def calculate_stoichiometry(schoenite_kg_h: float, kcl_kg_h: float,
                             conversion_fraction: float | None = None) -> StoichiometricResult:
    if schoenite_kg_h < 0 or kcl_kg_h < 0:
        raise ValueError("Les débits ne peuvent pas être négatifs.")
    n_s = schoenite_kg_h / MW.schoenite
    n_k = kcl_kg_h / MW.kcl
    xi_max_s = n_s
    xi_max_k = n_k / 2.0
    xi_max = min(xi_max_s, xi_max_k)
    limiting = "schoenite" if xi_max_s <= xi_max_k else "kcl"
    xi = xi_max if conversion_fraction is None else xi_max * conversion_fraction
    conv_s = 100.0 * xi / n_s if n_s else 0.0
    conv_k = 100.0 * (2.0 * xi) / n_k if n_k else 0.0
    return StoichiometricResult(n_s, n_k, xi, limiting, conv_s, conv_k)
