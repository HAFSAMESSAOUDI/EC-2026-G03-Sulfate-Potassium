"""Études paramétriques sur le modèle stœchiométrique."""
import pandas as pd
from k2so4.data.input_parameters import ProcessInputs
from k2so4.models.reaction_model import run_reaction
from k2so4.models.mass_balance import calculate_balance

def vary_parameter(base: ProcessInputs, parameter: str, values: list[float]) -> pd.DataFrame:
    rows = []
    allowed = {"schoenite_kg_h", "kcl_kg_h", "makeup_water_kg_h", "recycle_fraction"}
    if parameter not in allowed:
        raise ValueError(f"Paramètre inconnu. Choix : {sorted(allowed)}")
    for value in values:
        inputs = ProcessInputs(**{**base.__dict__, parameter: value})
        inputs.validate()
        reaction = run_reaction(inputs.schoenite_kg_h, inputs.kcl_kg_h, inputs.conversion_fraction)
        balance = calculate_balance(inputs.schoenite_kg_h, inputs.kcl_kg_h,
                                    inputs.makeup_water_kg_h, reaction, inputs.recycle_fraction)
        rows.append({"parameter": parameter, "value": value,
                     "k2so4_kg_h": reaction.k2so4_kg_h,
                     "schoenite_conversion_pct": reaction.schoenite_conversion_pct,
                     "purge_kg_h": balance.purge_kg_h,
                     "mgcl2_purge_wt_pct": 100*balance.species["purge"]["mgcl2"]/balance.purge_kg_h if balance.purge_kg_h else 0})
    return pd.DataFrame(rows)
