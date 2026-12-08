from k2so4.models.reaction_model import run_reaction
from k2so4.models.mass_balance import calculate_balance

def test_mass_balance_closes_with_group_molecular_weight():
    reaction = run_reaction(100.0, 37.0)
    balance = calculate_balance(100.0, 37.0, 44.1, reaction, 0.5)
    assert abs(balance.mass_error_pct) < 0.1
    assert abs(balance.purge_kg_h + balance.recycle_kg_h - balance.mother_liquor_kg_h) < 1e-9

def test_recycle_split():
    reaction = run_reaction(100.0, 37.0)
    balance = calculate_balance(100.0, 37.0, 44.1, reaction, 0.5)
    assert abs(balance.purge_kg_h - balance.recycle_kg_h) < 1e-9
