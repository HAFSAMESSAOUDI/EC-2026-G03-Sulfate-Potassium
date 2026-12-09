"""Équilibre liquide-solide idéal simplifié, piloté par une courbe de solubilité."""
from dataclasses import dataclass
from k2so4.thermodynamics.solubility import SolubilityCurve

@dataclass(frozen=True)
class EquilibriumResult:
    dissolved_k2so4_kg_h: float
    precipitated_k2so4_kg_h: float

def equilibrium_split(total_k2so4_kg_h: float, water_kg_h: float,
                      temperature_c: float, curve: SolubilityCurve) -> EquilibriumResult:
    if total_k2so4_kg_h < 0 or water_kg_h < 0:
        raise ValueError("Les débits ne peuvent pas être négatifs.")
    solubility = curve.at(temperature_c)  # g K2SO4 / 100 g eau
    capacity = water_kg_h * solubility / 100.0
    dissolved = min(total_k2so4_kg_h, capacity)
    return EquilibriumResult(dissolved, total_k2so4_kg_h - dissolved)
