"""Petites fonctions de calcul réutilisables."""
def kg_h_to_kmol_h(mass_flow_kg_h: float, molecular_weight_g_mol: float) -> float:
    if mass_flow_kg_h < 0 or molecular_weight_g_mol <= 0:
        raise ValueError("Débit >= 0 et masse molaire > 0 requis.")
    return mass_flow_kg_h / molecular_weight_g_mol

def safe_percentage(numerator: float, denominator: float) -> float:
    return 100.0 * numerator / denominator if denominator else 0.0
