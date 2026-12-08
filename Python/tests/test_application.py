from k2so4.application import run_parameter_study, simulate_process
from k2so4.data.input_parameters import ProcessInputs


def test_application_facade_uses_scientific_models_and_workbook_reference():
    inputs = ProcessInputs(conversion_fraction=1.0)
    result = simulate_process(inputs)

    assert result.product_kg_h > 86.0
    assert result.balance.purge_kg_h > 0.0
    assert result.balance.recycle_kg_h == result.balance.purge_kg_h
    assert len(result.comparison) == 5
    assert result.limiting_reagent_label == "KCl"
    assert result.max_extent_kmol_h >= result.extent_kmol_h


def test_application_parameter_study_delegates_to_analysis_module():
    inputs = ProcessInputs(conversion_fraction=1.0)
    result = run_parameter_study(inputs, "kcl_kg_h", [30.0, 37.0, 45.0])

    assert len(result) == 3
    assert list(result["value"]) == [30.0, 37.0, 45.0]
    assert (result["k2so4_kg_h"] > 0).all()
