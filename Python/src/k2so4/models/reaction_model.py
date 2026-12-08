"""Modèle de réaction chimique global."""
from dataclasses import dataclass
from k2so4.data.constants import MW
from .stoichiometry import calculate_stoichiometry

@dataclass(frozen=True)
class ReactionResult:
    extent_kmol_h: float
    k2so4_kg_h: float
    mgcl2_kg_h: float
    reaction_water_kg_h: float
    unreacted_schoenite_kg_h: float
    unreacted_kcl_kg_h: float
    schoenite_conversion_pct: float
    kcl_conversion_pct: float
    limiting_reagent: str

def run_reaction(schoenite_kg_h: float, kcl_kg_h: float,
                 conversion_fraction: float | None = None) -> ReactionResult:
    st = calculate_stoichiometry(schoenite_kg_h, kcl_kg_h, conversion_fraction)
    xi = st.extent_kmol_h
    return ReactionResult(
        extent_kmol_h=xi,
        k2so4_kg_h=2.0 * xi * MW.k2so4,
        mgcl2_kg_h=xi * MW.mgcl2,
        reaction_water_kg_h=6.0 * xi * MW.water,
        unreacted_schoenite_kg_h=max(0.0, schoenite_kg_h - xi * MW.schoenite),
        unreacted_kcl_kg_h=max(0.0, kcl_kg_h - 2.0 * xi * MW.kcl),
        schoenite_conversion_pct=st.schoenite_conversion_pct,
        kcl_conversion_pct=st.kcl_conversion_pct,
        limiting_reagent=st.limiting_reagent,
    )
