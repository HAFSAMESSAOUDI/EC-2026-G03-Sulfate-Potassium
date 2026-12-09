"""Façade applicative reliant l'interface aux modèles scientifiques K2SO4.

Ce module orchestre les modèles du package. Il ne redéfinit aucune équation
physico-chimique : les calculs restent dans ``models/``, ``analysis/`` et
``comparison/``.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd

from k2so4.analysis.sensitivity import vary_parameter
from k2so4.comparison.comparison import compare_results
from k2so4.comparison.dwsim_data import load_reference_values
from k2so4.data.constants import DWSIM_BASE_CASE, MW
from k2so4.data.input_parameters import ProcessInputs
from k2so4.models.mass_balance import MaterialBalance, calculate_balance
from k2so4.models.reaction_model import ReactionResult, run_reaction
from k2so4.utils.calculations import safe_percentage


DATA_WORKBOOK_PATH = (
    Path(__file__).resolve().parents[2] / "data" / "Resultats_Simulation_DWSIM_K2SO4.xlsx"
)


@dataclass(frozen=True)
class ProcessSimulation:
    """Résultats consolidés destinés à la couche de présentation."""

    inputs: ProcessInputs
    reaction: ReactionResult
    balance: MaterialBalance
    mgcl2_purge_wt_pct: float
    reference_values: dict[str, float]
    comparison: pd.DataFrame

    @property
    def product_kg_h(self) -> float:
        return self.reaction.k2so4_kg_h

    @property
    def conversion_pct(self) -> float:
        return self.reaction.schoenite_conversion_pct

    @property
    def extent_kmol_h(self) -> float:
        return self.reaction.extent_kmol_h

    @property
    def max_extent_kmol_h(self) -> float:
        # L'avancement maximal est celui du calcul stœchiométrique sans
        # conversion imposée ; on réutilise le modèle de stœchiométrie.
        from k2so4.models.stoichiometry import calculate_stoichiometry

        return calculate_stoichiometry(
            self.inputs.schoenite_kg_h, self.inputs.kcl_kg_h
        ).extent_kmol_h

    @property
    def limiting_reagent_label(self) -> str:
        return {
            "schoenite": "Schoénite",
            "kcl": "KCl",
        }.get(self.reaction.limiting_reagent, self.reaction.limiting_reagent)

    def schema_data(self) -> dict:
        """Données d'affichage du schéma, sans recalcul scientifique."""
        return {
            "xi": self.extent_kmol_h,
            "conversion": self.conversion_pct,
            "limiting": self.limiting_reagent_label,
            "product": self.product_kg_h,
            "mother": self.balance.mother_liquor_kg_h,
            "recycle": self.balance.recycle_kg_h,
            "purge": self.balance.purge_kg_h,
        }


def simulate_process(
    inputs: ProcessInputs,
    workbook_path: str | Path | None = None,
) -> ProcessSimulation:
    """Exécute le moteur scientifique et prépare les résultats pour la GUI."""
    inputs.validate()
    reaction = run_reaction(
        inputs.schoenite_kg_h,
        inputs.kcl_kg_h,
        inputs.conversion_fraction,
    )
    balance = calculate_balance(
        inputs.schoenite_kg_h,
        inputs.kcl_kg_h,
        inputs.makeup_water_kg_h,
        reaction,
        inputs.recycle_fraction,
    )
    mgcl2_pct = safe_percentage(
        balance.species["purge"]["mgcl2"], balance.purge_kg_h
    )

    reference_path = workbook_path
    if reference_path is None and DATA_WORKBOOK_PATH.exists():
        reference_path = DATA_WORKBOOK_PATH
    references = (
        load_reference_values(reference_path)
        if reference_path is not None
        else dict(DWSIM_BASE_CASE)
    )
    python_results = {
        "schoenite_conversion_pct": reaction.schoenite_conversion_pct,
        "k2so4_product_kg_h": reaction.k2so4_kg_h,
        "purge_kg_h": balance.purge_kg_h,
        "mgcl2_in_purge_wt_pct": mgcl2_pct,
        "mother_liquor_kg_h": balance.mother_liquor_kg_h,
    }
    comparison = compare_results(python_results, references)
    return ProcessSimulation(
        inputs=inputs,
        reaction=reaction,
        balance=balance,
        mgcl2_purge_wt_pct=mgcl2_pct,
        reference_values=references,
        comparison=comparison,
    )


def run_parameter_study(
    inputs: ProcessInputs, parameter: str, values: list[float]
) -> pd.DataFrame:
    """Délègue l'étude paramétrique au module scientifique existant."""
    return vary_parameter(inputs, parameter, values)


def molecular_weights_for_display() -> dict[str, float]:
    """Expose les masses molaires du package sous des libellés lisibles."""
    return {
        "Eau": MW.water,
        "KCl": MW.kcl,
        "K2SO4": MW.k2so4,
        "MgCl2": MW.mgcl2,
        "Schoenite": MW.schoenite,
    }
