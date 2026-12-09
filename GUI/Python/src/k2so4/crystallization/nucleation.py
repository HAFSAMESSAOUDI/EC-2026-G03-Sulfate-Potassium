"""Loi de nucléation empirique générique : paramètres à identifier expérimentalement."""
def nucleation_rate(supersaturation: float, k_n: float, exponent: float) -> float:
    if k_n < 0 or exponent <= 0:
        raise ValueError("k_n doit être >= 0 et l'exposant > 0.")
    driving_force = max(supersaturation - 1.0, 0.0)
    return k_n * driving_force ** exponent
