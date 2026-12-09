"""Calcul du rapport de sursaturation à partir d'une solubilité fournie."""
from k2so4.thermodynamics.solubility import SolubilityCurve

def supersaturation_ratio(k2so4_kg_h: float, water_kg_h: float,
                          temperature_c: float, curve: SolubilityCurve) -> float:
    if k2so4_kg_h < 0 or water_kg_h <= 0:
        raise ValueError("K2SO4 doit être >= 0 et l'eau > 0.")
    solubility = curve.at(temperature_c) / 100.0  # kg/kg eau
    if solubility == 0:
        raise ZeroDivisionError("Solubilité nulle : rapport de sursaturation indéfini.")
    concentration = k2so4_kg_h / water_kg_h
    return concentration / solubility
