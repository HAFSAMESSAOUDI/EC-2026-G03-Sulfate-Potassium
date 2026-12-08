"""Loi de croissance cristalline empirique générique."""
def crystal_growth_rate(supersaturation: float, k_g: float, exponent: float) -> float:
    if k_g < 0 or exponent <= 0:
        raise ValueError("k_g doit être >= 0 et l'exposant > 0.")
    driving_force = max(supersaturation - 1.0, 0.0)
    return k_g * driving_force ** exponent
