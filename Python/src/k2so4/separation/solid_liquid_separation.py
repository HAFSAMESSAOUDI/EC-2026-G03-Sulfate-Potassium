"""Séparation solide-liquide avec efficacité de récupération spécifiée."""
from dataclasses import dataclass

@dataclass(frozen=True)
class SeparationResult:
    recovered_solids_kg_h: float
    solids_lost_to_mother_liquor_kg_h: float

def separate_solids(crystals_kg_h: float, recovery_fraction: float = 1.0) -> SeparationResult:
    if crystals_kg_h < 0 or not 0 <= recovery_fraction <= 1:
        raise ValueError("Débit solide >= 0 et récupération comprise entre 0 et 1.")
    recovered = crystals_kg_h * recovery_fraction
    return SeparationResult(recovered, crystals_kg_h - recovered)
