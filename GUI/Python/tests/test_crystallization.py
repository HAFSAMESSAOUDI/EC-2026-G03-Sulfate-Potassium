import pytest
from k2so4.thermodynamics.solubility import SolubilityCurve
from k2so4.thermodynamics.equilibrium import equilibrium_split
from k2so4.thermodynamics.supersaturation import supersaturation_ratio
from k2so4.crystallization.crystallizer import simulate_crystallizer

def test_solubility_interpolation_and_equilibrium():
    curve = SolubilityCurve([20, 40], [10, 20])
    assert curve.at(30) == pytest.approx(15)
    result = equilibrium_split(10, 20, 30, curve)
    assert result.dissolved_k2so4_kg_h == pytest.approx(3)
    assert result.precipitated_k2so4_kg_h == pytest.approx(7)

def test_crystallizer_supersaturation():
    curve = SolubilityCurve([20, 40], [10, 20])
    result = simulate_crystallizer(10, 20, 30, curve)
    assert result.supersaturation == pytest.approx(3.3333333, rel=1e-5)
    assert result.crystals_kg_h == pytest.approx(7)
