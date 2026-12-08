# Modèle Python — Procédé K₂SO₄ (voie schoénite + KCl)

Ce dossier constitue le **moteur scientifique** du projet. Il est séparé de `GUI/` :
l'application web importera les fonctions de `src/k2so4/`.

## 1. Base documentaire utilisée

Le cas de base est repris du classeur `Resultats_Simulation_DWSIM_K2SO4.xlsx` :

- schoénite fraîche : 100 kg/h ;
- KCl frais : 37 kg/h ;
- eau d'appoint : 44,1 kg/h (hypothèse du groupe) ;
- recyclage : 50 % (hypothèse du groupe) ;
- masses molaires : feuille `Constantes` ;
- références de comparaison : feuille `Resume` ;
- compositions molaires DWSIM relevées manuellement : feuille `Donnees_brutes`.

Réaction globale retenue dans le classeur :

Schoénite + 2 KCl → 2 K₂SO₄ + MgCl₂ + 6 H₂O

La masse molaire de schoénite de 402,7218 g/mol est la valeur saisie dans le modèle DWSIM du groupe ; elle est conservée pour reproduire ce cas.

## 2. Limites importantes

Le classeur indique explicitement que le flowsheet livré utilise `Raoult's Law`, sans ions.
La cristallisation y est remplacée par une conversion imposée dans le réacteur et une séparation
idéale (tout le K₂SO₄ vers le produit). Le classeur ne fournit pas de courbe validée de solubilité,
ni de constantes de nucléation ou de croissance.

En conséquence :
- `models/` implémente le bilan stœchiométrique et la séparation idéale du cas de base ;
- `thermodynamics/` et `crystallization/` sont des modules génériques prêts à recevoir des données
  expérimentales ou bibliographiques vérifiées ;
- aucune solubilité ou constante cinétique arbitraire n'est intégrée par défaut ;
- les températures, fractions vapeur et puissances signalées comme artefacts dans le classeur
  ne sont pas utilisées pour valider le modèle ;
- les références DWSIM sont signalées comme valeurs relevées manuellement, pas comme export natif.

## 3. Installation

Depuis le dossier `Python/` :

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
```

## 4. Exécuter le cas de base

```powershell
python scripts/run_simulation.py
```

## 5. Lancer les tests

```powershell
pytest
```

## 6. Importer le moteur dans GUI/

Après `pip install -e ..\\Python` depuis le dossier racine du dépôt (ou installation depuis la racine
avec le chemin approprié), l'interface peut utiliser :

```python
from k2so4.data.input_parameters import ProcessInputs
from k2so4.models.reaction_model import run_reaction
from k2so4.models.mass_balance import calculate_balance
```

Ne duplique pas les équations dans `GUI/app.py` : importe-les depuis ce package.

## 7. Couche applicative

`src/k2so4/application.py` fournit la façade utilisée par `GUI/app.py`. Elle orchestre les fonctions de réaction, de bilan matière, de comparaison DWSIM et d’étude paramétrique sans recopier leurs équations. L’interface envoie `conversion_fraction` comme fraction de l’avancement stœchiométrique maximal ; la conversion effective de la schoénite est calculée par le modèle de stœchiométrie.

## 8. Développement futur

1. Remplacer les valeurs de référence manuelles par un export CSV DWSIM vérifié.
2. Ajouter une table de solubilité K₂SO₄ (température, solubilité) avec source et domaine de validité.
3. Vérifier l'équilibre de phase et les effets des ions K⁺, Mg²⁺, Cl⁻ et SO₄²⁻.
4. Identifier expérimentalement les constantes cinétiques avant d'activer nucléation et croissance.
5. Ajouter un modèle de séparation avec efficacité mesurée plutôt qu'une récupération idéale.
