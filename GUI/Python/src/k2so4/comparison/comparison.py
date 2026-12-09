"""Comparaison des indicateurs calculés en Python avec les références DWSIM."""
import pandas as pd
from k2so4.analysis.performance import relative_error_pct

def compare_results(python_results: dict, dwsim_results: dict) -> pd.DataFrame:
    labels = {
        "schoenite_conversion_pct": ("Conversion schoénite", "%"),
        "k2so4_product_kg_h": ("K2SO4 produit", "kg/h"),
        "purge_kg_h": ("Débit de purge", "kg/h"),
        "mgcl2_in_purge_wt_pct": ("MgCl2 dans la purge", "% massique"),
        "mother_liquor_kg_h": ("Liqueur mère", "kg/h"),
    }
    rows = []
    for key, (label, unit) in labels.items():
        if key in python_results and key in dwsim_results:
            ref, calc = float(dwsim_results[key]), float(python_results[key])
            rows.append({"Indicateur": label, "Unité": unit, "DWSIM": ref,
                         "Python": calc, "Écart relatif (%)": relative_error_pct(ref, calc)})
    return pd.DataFrame(rows)
