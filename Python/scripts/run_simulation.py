"""Exécuter le cas de base depuis le terminal."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from k2so4.data.input_parameters import ProcessInputs
from k2so4.models.reaction_model import run_reaction
from k2so4.models.mass_balance import calculate_balance
from k2so4.comparison.dwsim_data import load_reference_values
from k2so4.comparison.comparison import compare_results

def main():
    inputs = ProcessInputs()
    inputs.validate()
    reaction = run_reaction(inputs.schoenite_kg_h, inputs.kcl_kg_h, inputs.conversion_fraction)
    balance = calculate_balance(inputs.schoenite_kg_h, inputs.kcl_kg_h,
                                inputs.makeup_water_kg_h, reaction, inputs.recycle_fraction)
    mg_purge_pct = (100 * balance.species["purge"]["mgcl2"] / balance.purge_kg_h
                    if balance.purge_kg_h else 0.0)
    python_results = {
        "schoenite_conversion_pct": reaction.schoenite_conversion_pct,
        "k2so4_product_kg_h": reaction.k2so4_kg_h,
        "purge_kg_h": balance.purge_kg_h,
        "mgcl2_in_purge_wt_pct": mg_purge_pct,
        "mother_liquor_kg_h": balance.mother_liquor_kg_h,
    }
    print("\\n=== CAS DE BASE PYTHON ===")
    print(f"Réactif limitant : {reaction.limiting_reagent}")
    print(f"Avancement : {reaction.extent_kmol_h:.6f} kmol/h")
    print(f"K2SO4 produit : {reaction.k2so4_kg_h:.4f} kg/h")
    print(f"Conversion schoénite : {reaction.schoenite_conversion_pct:.4f} %")
    print(f"Purge : {balance.purge_kg_h:.4f} kg/h")
    print(f"Recyclage : {balance.recycle_kg_h:.4f} kg/h")
    print(f"Écart bilan global : {balance.mass_error_pct:.6f} %")
    ref = load_reference_values()
    print("\\n=== COMPARAISON AVEC RÉFÉRENCE DWSIM ===")
    print(compare_results(python_results, ref).to_string(index=False))

if __name__ == "__main__":
    main()
