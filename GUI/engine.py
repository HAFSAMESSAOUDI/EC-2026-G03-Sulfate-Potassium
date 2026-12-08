"""Compatibilité historique : délègue désormais tous les calculs à Python/.

L'interface actuelle doit importer directement ``k2so4.application``.
Ce module est conservé temporairement pour les anciens imports éventuels.
"""
from k2so4.application import molecular_weights_for_display, simulate_process
from k2so4.data.constants import BASE_FEEDS_KG_H, BASE_RECYCLE_FRACTION, DWSIM_BASE_CASE
from k2so4.data.input_parameters import ProcessInputs

MW = molecular_weights_for_display()
DWSIM_REF = {
    "Schoénite fraîche (kg/h)": BASE_FEEDS_KG_H["schoenite"],
    "KCl frais (kg/h)": BASE_FEEDS_KG_H["kcl"],
    "Eau d'appoint (kg/h)": BASE_FEEDS_KG_H["water"],
    "Conversion schoénite (%)": DWSIM_BASE_CASE["schoenite_conversion_pct"],
    "K2SO4 produit (kg/h)": DWSIM_BASE_CASE["k2so4_product_kg_h"],
    "Purge (kg/h)": DWSIM_BASE_CASE["purge_kg_h"],
    "MgCl2 dans purge (% massique)": DWSIM_BASE_CASE["mgcl2_in_purge_wt_pct"],
    "Liqueur mère avant splitter (kg/h)": DWSIM_BASE_CASE["mother_liquor_kg_h"],
    "Écart bilan global (%)": DWSIM_BASE_CASE["overall_balance_error_pct"],
    "Taux recyclage": BASE_RECYCLE_FRACTION,
}


def simulate(schoenite, kcl, water, conversion_pct, recycle):
    """Ancienne signature GUI, maintenant reliée au moteur Python canonique."""
    result = simulate_process(
        ProcessInputs(
            schoenite_kg_h=float(schoenite),
            kcl_kg_h=float(kcl),
            makeup_water_kg_h=float(water),
            conversion_fraction=float(conversion_pct) / 100.0,
            recycle_fraction=float(recycle),
        )
    )
    balance = result.balance
    reaction = result.reaction
    return {
        "xi": reaction.extent_kmol_h,
        "xi_max": result.max_extent_kmol_h,
        "limiting": result.limiting_reagent_label,
        "product": reaction.k2so4_kg_h,
        "purge": balance.purge_kg_h,
        "mother": balance.mother_liquor_kg_h,
        "recycle": balance.recycle_kg_h,
        "mg_pct": result.mgcl2_purge_wt_pct,
        "conversion": reaction.schoenite_conversion_pct,
        "balance_error": balance.mass_error_kg_h,
        "balance_pct": balance.mass_error_pct,
        "total_fresh": balance.fresh_inputs_kg_h,
        "total_outputs": balance.net_outputs_kg_h,
        "purge_components": balance.species["purge"],
        "mother_components": balance.species["mother_liquor"],
        "purge_split": balance.species["purge"],
        "recycle_split": balance.species["recycle"],
        "water_product_side": reaction.reaction_water_kg_h + float(water),
        "mgcl2": reaction.mgcl2_kg_h,
        "schoenite_unreacted": reaction.unreacted_schoenite_kg_h,
        "kcl_unreacted": reaction.unreacted_kcl_kg_h,
    }
