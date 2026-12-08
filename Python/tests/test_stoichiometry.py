from k2so4.models.stoichiometry import calculate_stoichiometry
from k2so4.models.reaction_model import run_reaction

def test_kcl_is_limiting_for_workbook_base_case():
    result = calculate_stoichiometry(100.0, 37.0)
    assert result.limiting_reagent == "kcl"
    assert 99.8 < result.schoenite_conversion_pct < 100.0

def test_reaction_products_follow_stoichiometry():
    result = run_reaction(100.0, 37.0)
    assert result.k2so4_kg_h > 86.0
    assert result.mgcl2_kg_h > 0
    assert result.unreacted_kcl_kg_h == 0
