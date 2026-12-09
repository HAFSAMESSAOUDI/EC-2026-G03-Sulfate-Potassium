"""Solubilité : interpolation uniquement à partir de données expérimentales fournies.

Aucune corrélation numérique par défaut n'est incluse : le classeur ne contient pas
de courbe de solubilité K2SO4 validée.
"""
from dataclasses import dataclass
import numpy as np

@dataclass
class SolubilityCurve:
    temperature_c: list[float]
    solubility_g_per_100g_water: list[float]

    def __post_init__(self):
        if len(self.temperature_c) < 2 or len(self.temperature_c) != len(self.solubility_g_per_100g_water):
            raise ValueError("Fournir au moins deux couples température-solubilité.")
        if any(b <= a for a, b in zip(self.temperature_c, self.temperature_c[1:])):
            raise ValueError("Les températures doivent être strictement croissantes.")
        if any(v < 0 for v in self.solubility_g_per_100g_water):
            raise ValueError("La solubilité ne peut pas être négative.")

    def at(self, temperature_c: float) -> float:
        if not self.temperature_c[0] <= temperature_c <= self.temperature_c[-1]:
            raise ValueError("Température hors de la plage des données : pas d'extrapolation.")
        return float(np.interp(temperature_c, self.temperature_c, self.solubility_g_per_100g_water))
