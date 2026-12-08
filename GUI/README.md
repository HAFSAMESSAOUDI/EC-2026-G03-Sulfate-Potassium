
# Application web Python — Procédé K₂SO₄

## Lancer l'application sous Windows

1. Installer Python 3.10 ou une version plus récente.
2. Ouvrir PowerShell dans le dossier du projet.
3. Créer un environnement virtuel :

```powershell
python -m venv .venv
.venv\Scripts\activate
```

4. Installer les bibliothèques :

```powershell
pip install -r requirements.txt
```

5. Démarrer l'application :

```powershell
streamlit run app.py
```

L'application s'ouvrira dans le navigateur, généralement à l'adresse `http://localhost:8501`.

## Contenu

- `app.py` : application interactive Streamlit.
- `data/Resultats_Simulation_DWSIM_K2SO4.xlsx` : classeur de référence fourni.
- `requirements.txt` : dépendances Python.

## Fonctionnalités

- Modification des débits d'alimentation.
- Modification de la conversion et du taux de recyclage.
- Calcul stœchiométrique de l'avancement et du K₂SO₄.
- Bilans matière et débits des courants.
- Comparaison avec les valeurs DWSIM du classeur.
- Études paramétriques et export CSV.

## Limite scientifique essentielle

Cette version est un modèle stœchiométrique global simplifié conçu pour comparer les calculs Python au cas DWSIM du classeur. Elle ne calcule pas la solubilité, la sursaturation, la nucléation ou la croissance des cristaux. Le modèle DWSIM de référence utilise Raoult's Law sans ions et un séparateur idéal ; il ne représente donc pas une simulation thermodynamique rigoureuse de la cristallisation.
