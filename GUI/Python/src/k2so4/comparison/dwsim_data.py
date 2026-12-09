"""Chargement des références DWSIM depuis le classeur fourni ou un export utilisateur."""
from pathlib import Path
import pandas as pd
from openpyxl import load_workbook
from k2so4.data.constants import DWSIM_BASE_CASE

def load_reference_values(workbook_path: str | Path | None = None) -> dict:
    if workbook_path is None:
        return dict(DWSIM_BASE_CASE)
    path = Path(workbook_path)
    if not path.exists():
        raise FileNotFoundError(path)
    wb = load_workbook(path, data_only=True, read_only=True)
    if "Resume" not in wb.sheetnames:
        raise ValueError("La feuille 'Resume' est absente du classeur.")
    ws = wb["Resume"]
    # La feuille Resume contient les indicateurs en colonne A et valeurs calculées en B.
    labels = {str(ws.cell(r, 1).value).strip(): ws.cell(r, 2).value for r in range(1, ws.max_row+1)}
    mapping = {
        "schoenite_conversion_pct": "Conversion globale de la schoénite",
        "k2so4_product_kg_h": "K2SO4 produit",
        "purge_kg_h": "Débit de purge",
        "mgcl2_in_purge_wt_pct": "% massique de MgCl2 dans la purge",
        "mother_liquor_kg_h": "Débit de liqueur mère avant le splitter",
        "overall_balance_error_pct": "Écart du bilan global (entrées - sorties)",
    }
    result = {}
    for key, label in mapping.items():
        if label in labels and isinstance(labels[label], (int, float)):
            result[key] = float(labels[label])
    return result

def load_raw_dwsim_streams(workbook_path: str | Path) -> pd.DataFrame:
    """Lit les fractions molaires et débits saisis manuellement dans Donnees_brutes."""
    path = Path(workbook_path)
    if not path.exists():
        raise FileNotFoundError(path)
    return pd.read_excel(path, sheet_name="Donnees_brutes", header=2)
