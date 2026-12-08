"""Fonctions utilitaires de lecture du classeur de résultats."""
from pathlib import Path
import pandas as pd

def read_excel_sheet(path: str | Path, sheet_name: str) -> pd.DataFrame:
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(path)
    return pd.read_excel(path, sheet_name=sheet_name)

def read_dwsim_raw_data(path: str | Path) -> pd.DataFrame:
    return pd.read_excel(path, sheet_name="Donnees_brutes", header=2)
