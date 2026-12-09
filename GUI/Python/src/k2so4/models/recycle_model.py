"""Répartition de la liqueur mère entre purge et recyclage."""
from dataclasses import dataclass

@dataclass(frozen=True)
class RecycleSplit:
    mother_liquor_kg_h: float
    purge_kg_h: float
    recycle_kg_h: float
    purge_components_kg_h: dict
    recycle_components_kg_h: dict

def split_mother_liquor(components_kg_h: dict, recycle_fraction: float) -> RecycleSplit:
    if not 0 <= recycle_fraction < 1:
        raise ValueError("La fraction de recyclage doit être dans [0, 1[.")
    purge_comp = {k: v * (1 - recycle_fraction) for k, v in components_kg_h.items()}
    recycle_comp = {k: v * recycle_fraction for k, v in components_kg_h.items()}
    return RecycleSplit(sum(components_kg_h.values()), sum(purge_comp.values()),
                        sum(recycle_comp.values()), purge_comp, recycle_comp)
