"""Paramètres d'entrée du cas de simulation."""
from dataclasses import dataclass
from .constants import BASE_FEEDS_KG_H, BASE_RECYCLE_FRACTION

@dataclass(frozen=True)
class ProcessInputs:
    schoenite_kg_h: float = BASE_FEEDS_KG_H["schoenite"]
    kcl_kg_h: float = BASE_FEEDS_KG_H["kcl"]
    makeup_water_kg_h: float = BASE_FEEDS_KG_H["water"]
    recycle_fraction: float = BASE_RECYCLE_FRACTION
    conversion_fraction: float | None = None
    # None = conversion stœchiométrique limitée par les réactifs (KCl ou schoénite).

    def validate(self) -> None:
        for name in ("schoenite_kg_h", "kcl_kg_h", "makeup_water_kg_h"):
            if getattr(self, name) < 0:
                raise ValueError(f"{name} doit être positif ou nul.")
        if not 0 <= self.recycle_fraction < 1:
            raise ValueError("recycle_fraction doit être compris entre 0 inclus et 1 exclu.")
        if self.conversion_fraction is not None and not 0 <= self.conversion_fraction <= 1:
            raise ValueError("conversion_fraction doit être comprise entre 0 et 1.")
