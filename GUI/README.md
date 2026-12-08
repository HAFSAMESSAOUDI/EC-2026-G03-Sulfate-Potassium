# Application Streamlit — Procédé K₂SO₄

Le projet est organisé en deux couches :

- `Python/` : package scientifique canonique (`k2so4`), qui contient les équations, modèles et calculs.
- `GUI/` : interface Streamlit, qui collecte les paramètres, appelle la façade applicative et présente les résultats.

`Python/src/k2so4/application.py` est la façade entre les deux parties. `GUI/app.py` ne recalcule pas la réaction ni le bilan matière. `GUI/engine.py` est conservé uniquement comme adaptateur de compatibilité et délègue les calculs au package scientifique.

## Installation

Depuis le dossier racine du projet :

```bash
python -m venv .venv
```

Windows PowerShell :

```powershell
.venv\Scripts\Activate.ps1
pip install -r Python/requirements.txt
pip install -e ./Python
pip install -r GUI/requirements.txt
```

Linux / macOS :

```bash
source .venv/bin/activate
pip install -r Python/requirements.txt
pip install -e ./Python
pip install -r GUI/requirements.txt
```

## Lancer l'interface

Depuis la racine du projet :

```bash
streamlit run GUI/app.py
```

## Lancer le moteur sans interface

```bash
python Python/scripts/run_simulation.py
```

## Lancer les tests

```bash
python -m pytest Python/tests -q
```

Le classeur `Python/data/Resultats_Simulation_DWSIM_K2SO4.xlsx` est utilisé pour charger les valeurs de référence de la feuille `Resume`. Les références DWSIM sont documentées dans le classeur comme des valeurs relevées manuellement sur des captures d'écran, et non comme un export natif.

## Périmètre scientifique

Le cas de base conserve le modèle stœchiométrique, la séparation idéale et le splitter déjà présents dans `Python/src/k2so4/`. Les modules de solubilité, d'équilibre et de cristallisation restent des modules génériques qui nécessitent des données expérimentales ou bibliographiques vérifiées avant d'être utilisés dans une simulation prédictive.
