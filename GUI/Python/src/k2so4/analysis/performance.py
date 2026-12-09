"""Indicateurs de performance du procédé."""
def k2so4_yield_pct(actual_product_kg_h: float, theoretical_product_kg_h: float) -> float:
    if theoretical_product_kg_h <= 0:
        return 0.0
    return 100.0 * actual_product_kg_h / theoretical_product_kg_h

def relative_error_pct(reference: float, calculated: float) -> float:
    if reference == 0:
        return 0.0 if calculated == 0 else float("inf")
    return 100.0 * (calculated - reference) / reference
