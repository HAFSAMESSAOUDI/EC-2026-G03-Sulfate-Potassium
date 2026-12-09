"""Modèle de cristalliseur à l'équilibre avec lois cinétiques optionnelles."""
from dataclasses import dataclass
from k2so4.thermodynamics.solubility import SolubilityCurve
from k2so4.thermodynamics.equilibrium import equilibrium_split
from k2so4.thermodynamics.supersaturation import supersaturation_ratio
from .nucleation import nucleation_rate
from .crystal_growth import crystal_growth_rate

@dataclass(frozen=True)
class CrystallizerResult:
    dissolved_k2so4_kg_h: float
    crystals_kg_h: float
    supersaturation: float
    nucleation_rate: float | None = None
    growth_rate: float | None = None

def simulate_crystallizer(k2so4_feed_kg_h: float, water_kg_h: float,
                          temperature_c: float, solubility_curve: SolubilityCurve,
                          kinetic_parameters: dict | None = None) -> CrystallizerResult:
    eq = equilibrium_split(k2so4_feed_kg_h, water_kg_h, temperature_c, solubility_curve)
    s = supersaturation_ratio(k2so4_feed_kg_h, water_kg_h, temperature_c, solubility_curve)
    nb = gr = None
    if kinetic_parameters is not None:
        nb = nucleation_rate(s, kinetic_parameters["k_n"], kinetic_parameters["n"])
        gr = crystal_growth_rate(s, kinetic_parameters["k_g"], kinetic_parameters["g"])
    return CrystallizerResult(eq.dissolved_k2so4_kg_h, eq.precipitated_k2so4_kg_h, s, nb, gr)
