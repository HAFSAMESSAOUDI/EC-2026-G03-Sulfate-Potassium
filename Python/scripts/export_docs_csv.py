"""Génère les CSV de la documentation Sphinx dans docs/data/."""
from pathlib import Path
import csv
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
OUT = ROOT.parent / "docs" / "data"
OUT.mkdir(parents=True, exist_ok=True)

from k2so4.data.input_parameters import ProcessInputs
from k2so4.models.reaction_model import run_reaction
from k2so4.models.mass_balance import calculate_balance

BASE = ProcessInputs()
ENTETES_RESULTATS = [
    "K2SO4 produit (kg/h)",
    "Conversion schoénite (%)",
    "Purge (kg/h)",
    "MgCl2 dans la purge (% massique)",
    "Liqueur mère (kg/h)",
]


def calcul(schoenite=None, kcl=None, eau=None, recycle=None):
    schoenite = BASE.schoenite_kg_h if schoenite is None else schoenite
    kcl = BASE.kcl_kg_h if kcl is None else kcl
    eau = BASE.makeup_water_kg_h if eau is None else eau
    recycle = BASE.recycle_fraction if recycle is None else recycle

    r = run_reaction(schoenite, kcl, BASE.conversion_fraction)
    b = calculate_balance(schoenite, kcl, eau, r, recycle)
    mg = (100 * b.species["purge"]["mgcl2"] / b.purge_kg_h) if b.purge_kg_h else 0.0
    return [
        round(r.k2so4_kg_h, 3),
        round(r.schoenite_conversion_pct, 3),
        round(b.purge_kg_h, 3),
        round(mg, 3),
        round(b.mother_liquor_kg_h, 3),
    ]


def ecrire(nom, entete_var, valeurs, **kw_name):
    """kw_name : nom du paramètre de calcul à faire varier."""
    (param,) = kw_name.keys()
    with open(OUT / nom, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([entete_var] + ENTETES_RESULTATS)
        for v in valeurs:
            w.writerow([v] + calcul(**{param: v}))
    print("écrit :", OUT / nom)


if __name__ == "__main__":
    # Mêmes conditions que les titres des tableaux de 05_python.rst
    ecrire("eau.csv", "Eau d'appoint (kg/h)",
           [44.1, 75, 100, 150, 200], eau=None) if False else None

    # Eau d'appoint
    with open(OUT / "eau.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Eau d'appoint (kg/h)"] + ENTETES_RESULTATS)
        for eau in [44.1, 75, 100, 150, 200]:
            w.writerow([eau] + calcul(eau=eau))

    # Recyclage (eau d'appoint 150 kg/h)
    with open(OUT / "recyclage.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Recyclage (%)"] + ENTETES_RESULTATS)
        for rec in [0, 0.25, 0.50, 0.75]:
            w.writerow([int(rec * 100)] + calcul(eau=150, recycle=rec))

    # Débit de KCl (eau d'appoint 150 kg/h)
    with open(OUT / "kcl.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["KCl (kg/h)"] + ENTETES_RESULTATS)
        for kcl in [30, 35, 37.0, 40, 45]:
            w.writerow([kcl] + calcul(eau=150, kcl=kcl))

    print("Terminé.")