"""Bilans matière globaux et par espèce pour le modèle stœchiométrique."""
from dataclasses import dataclass
from k2so4.models.reaction_model import ReactionResult

@dataclass(frozen=True)
class MaterialBalance:
    fresh_inputs_kg_h: float
    product_kg_h: float
    mother_liquor_kg_h: float
    purge_kg_h: float
    recycle_kg_h: float
    net_outputs_kg_h: float
    mass_error_kg_h: float
    mass_error_pct: float
    species: dict

def calculate_balance(schoenite_kg_h: float, kcl_kg_h: float, makeup_water_kg_h: float,
                      reaction: ReactionResult, recycle_fraction: float) -> MaterialBalance:
    # Séparation idéale correspondant à l'hypothèse de CS-1 dans le classeur :
    # tout le K2SO4 formé va au produit. Les espèces restantes forment la liqueur mère.
    mother_species = {
        "water": makeup_water_kg_h + reaction.reaction_water_kg_h,
        "kcl": reaction.unreacted_kcl_kg_h,
        "k2so4": 0.0,
        "mgcl2": reaction.mgcl2_kg_h,
        "schoenite": reaction.unreacted_schoenite_kg_h,
    }
    # Les espèces calculées ci-dessus représentent le débit net de sous-produits
    # quittant le procédé. Pour représenter la boucle stationnaire, le débit brut
    # vers le splitter vaut net/(1-r). La purge vaut le débit net et le recyclage
    # est un courant interne qui retourne au procédé.
    mother_net = sum(mother_species.values())
    gross_factor = 1.0 / (1.0 - recycle_fraction)
    gross_mother_species = {k: v * gross_factor for k, v in mother_species.items()}
    purge_species = {k: v * (1.0 - recycle_fraction) for k, v in gross_mother_species.items()}
    recycle_species = {k: v * recycle_fraction for k, v in gross_mother_species.items()}
    mother_gross = sum(gross_mother_species.values())
    purge = sum(purge_species.values())
    recycle = sum(recycle_species.values())
    product = reaction.k2so4_kg_h
    fresh = schoenite_kg_h + kcl_kg_h + makeup_water_kg_h
    outputs = product + purge
    err = fresh - outputs
    err_pct = 100.0 * err / fresh if fresh else 0.0
    return MaterialBalance(fresh, product, mother_gross, purge, recycle, outputs, err, err_pct,
                           {"mother_liquor": gross_mother_species,
                            "purge": purge_species,
                            "recycle": recycle_species})
