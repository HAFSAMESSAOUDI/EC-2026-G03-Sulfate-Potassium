from pathlib import Path
import sys

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

# Permet aussi le lancement depuis la racine du dépôt sans installation préalable.
GUI_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = GUI_DIR.parent
if str(GUI_DIR) not in sys.path:
    sys.path.insert(0, str(GUI_DIR))
PYTHON_SRC = PROJECT_ROOT / "Python" / "src"
if str(PYTHON_SRC) not in sys.path:
    sys.path.insert(0, str(PYTHON_SRC))

from k2so4.application import (  # noqa: E402
    molecular_weights_for_display,
    run_parameter_study,
    simulate_process,
)
from k2so4.data.input_parameters import ProcessInputs  # noqa: E402
from schema import schema_html  # noqa: E402

st.set_page_config(page_title="K₂SO₄ | Simulation Python", page_icon="⚗️", layout="wide")

css = (Path(__file__).parent / "style.css").read_text(encoding="utf-8")
st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def show(fig):
    fig.update_layout(
        template="plotly_white",
        font_family="IBM Plex Sans",
        colorway=["#6D4AC4", "#14213D"],
        margin=dict(l=10, r=10, t=60, b=10),
    )
    st.plotly_chart(fig, width="stretch", theme=None)


def reset():
    for key in ("schoenite", "kcl", "water", "conversion", "recycle"):
        st.session_state.pop(key, None)


st.markdown(
    '<div class="hero"><h1>Cristallisation du sulfate de potassium</h1>'
    '<p>Voie A : conversion de la schoénite par KCl. '
    'Simulation Python comparée à DWSIM.</p></div>',
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("Paramètres opératoires")
    schoenite = st.number_input(
        "Schoénite fraîche (kg/h)", min_value=0.0, value=100.0, step=5.0, key="schoenite"
    )
    kcl = st.number_input("KCl frais (kg/h)", min_value=0.0, value=37.0, step=1.0, key="kcl")
    water = st.number_input(
        "Eau d'appoint (kg/h)", min_value=0.0, value=44.1, step=5.0, key="water"
    )
    conversion = st.slider(
        "Fraction de l'avancement maximal (%)",
        0.0,
        100.0,
        100.0,
        0.01,
        key="conversion",
    )
    st.caption("La conversion réelle de la schoénite est calculée par le moteur à partir de cette fraction et du réactif limitant.")
    recycle = st.slider("Fraction recyclée (%)", 0, 90, 50, 1, key="recycle") / 100.0
    st.button("Réinitialiser les paramètres", on_click=reset, width="stretch")
    st.divider()
    st.caption("Masses molaires issues du package scientifique Python.")
    with st.expander("Afficher les constantes"):
        for name, value in molecular_weights_for_display().items():
            st.write(f"{name} : **{value:g}**")

inputs = ProcessInputs(
    schoenite_kg_h=schoenite,
    kcl_kg_h=kcl,
    makeup_water_kg_h=water,
    conversion_fraction=conversion / 100.0,
    recycle_fraction=recycle,
)

try:
    result = simulate_process(inputs)
except (ValueError, ZeroDivisionError) as exc:
    st.error(f"Impossible de réaliser la simulation : {exc}")
    st.stop()

reaction = result.reaction
balance = result.balance
cards = [
    ("K₂SO₄ produit", result.product_kg_h, "kg/h"),
    ("Conversion calculée", result.conversion_pct, "%"),
    ("Purge", balance.purge_kg_h, "kg/h"),
    ("MgCl₂ dans la purge", result.mgcl2_purge_wt_pct, "%"),
]
st.markdown(
    '<div class="kpis">'
    + "".join(
        f'<div class="kpi"><span>{name}</span><b>{value:.3f} {unit}</b></div>'
        for name, value, unit in cards
    )
    + "</div>",
    unsafe_allow_html=True,
)
st.info(
    f"Réactif limitant selon la stœchiométrie : **{result.limiting_reagent_label}**. "
    f"Avancement maximal : {result.max_extent_kmol_h:.5f} kmol/h."
)

tab0, tab1, tab2, tab3, tab4 = st.tabs(
    ["Schéma du procédé", "Bilan matière", "Comparaison DWSIM / Python", "Étude paramétrique", "Méthode & limites"]
)

with tab0:
    st.iframe(schema_html(result.schema_data(), schoenite, kcl, water, recycle), height=340)
    st.caption("Schéma simplifié du modèle Python. Les valeurs suivent les paramètres de la barre latérale.")

with tab1:
    st.markdown("### Débits des courants calculés")
    species_labels = {
        "water": "Eau",
        "kcl": "KCl",
        "k2so4": "K₂SO₄",
        "mgcl2": "MgCl₂",
        "schoenite": "Schoénite",
    }

    def display_species(values):
        return {species_labels[key]: value for key, value in values.items()}

    fresh = {
        "Eau": water,
        "KCl": kcl,
        "K₂SO₄": 0.0,
        "MgCl₂": 0.0,
        "Schoénite": schoenite,
    }
    streams = pd.DataFrame(
        [
            {"Courant": "Alimentation fraîche", **fresh},
            {
                "Courant": "Produit K₂SO₄ (séparateur idéal)",
                "Eau": 0.0,
                "KCl": 0.0,
                "K₂SO₄": reaction.k2so4_kg_h,
                "MgCl₂": 0.0,
                "Schoénite": 0.0,
            },
            {"Courant": "Liqueur mère avant splitter", **display_species(balance.species["mother_liquor"])},
            {"Courant": "Purge", **display_species(balance.species["purge"])},
            {"Courant": "Recyclage", **display_species(balance.species["recycle"])},
        ]
    ).fillna(0)
    component_columns = ["Eau", "KCl", "K₂SO₄", "MgCl₂", "Schoénite"]
    streams["Total (kg/h)"] = streams[component_columns].sum(axis=1)
    st.dataframe(streams.round(5), width="stretch", hide_index=True)
    st.markdown("### Vérification du bilan global")
    b1, b2, b3 = st.columns(3)
    b1.metric("Entrées fraîches", f"{balance.fresh_inputs_kg_h:.4f} kg/h")
    b2.metric("Sorties nettes (produit + purge)", f"{balance.net_outputs_kg_h:.4f} kg/h")
    b3.metric("Écart relatif", f"{balance.mass_error_pct:.4f} %")
    fig = px.bar(
        pd.DataFrame(
            {
                "Courant": ["Produit K₂SO₄", "Purge", "Recyclage interne"],
                "Débit (kg/h)": [result.product_kg_h, balance.purge_kg_h, balance.recycle_kg_h],
            }
        ),
        x="Courant",
        y="Débit (kg/h)",
        title="Répartition des débits",
    )
    show(fig)
    st.download_button(
        "Télécharger les courants en CSV",
        streams.to_csv(index=False).encode("utf-8-sig"),
        "courants_python_K2SO4.csv",
        "text/csv",
    )

with tab2:
    st.markdown("### Référence DWSIM extraite du classeur fourni")
    comp = result.comparison.rename(
        columns={"Indicateur": "Indicateur", "Écart relatif (%)": "Écart Python-DWSIM (%)"}
    )
    st.dataframe(comp.round(5), width="stretch", hide_index=True)
    fig = px.bar(
        comp.melt(
            id_vars="Indicateur",
            value_vars=["DWSIM", "Python"],
            var_name="Outil",
            value_name="Valeur",
        ),
        x="Outil",
        y="Valeur",
        color="Outil",
        facet_col="Indicateur",
        facet_col_wrap=3,
        title="Comparaison des résultats",
        height=620,
    )
    fig.update_yaxes(matches=None, showticklabels=True)
    fig.update_xaxes(matches=None, title=None, showticklabels=False)
    fig.for_each_annotation(lambda annotation: annotation.update(text=annotation.text.split("=")[-1]))
    show(fig)
    st.warning(
        "Les valeurs DWSIM de référence sont issues de lectures manuelles de captures d'écran "
        "consignées dans le classeur ; elles ne constituent pas un export CSV natif. "
        "L'écart doit être interprété en tenant compte des limites du modèle."
    )
    st.download_button(
        "Télécharger la comparaison CSV",
        comp.to_csv(index=False).encode("utf-8-sig"),
        "comparaison_DWSIM_Python.csv",
        "text/csv",
    )

with tab3:
    st.markdown("### Influence des paramètres sur la production de K₂SO₄")
    st.caption("Chaque courbe fait varier un seul paramètre, les autres étant maintenus à leur valeur actuelle.")
    n = 21
    parameter_specs = [
        ("Eau d'appoint (kg/h)", "makeup_water_kg_h", np.linspace(max(0, water * 0.2), max(1, water * 2), n)),
        ("Taux de recyclage (%)", "recycle_fraction", np.linspace(0, 0.9, n)),
        ("KCl (kg/h)", "kcl_kg_h", np.linspace(max(0, kcl * 0.5), max(1, kcl * 1.5), n)),
    ]
    study_frames = []
    for label, parameter, values in parameter_specs:
        frame = run_parameter_study(inputs, parameter, [float(value) for value in values])
        frame["Paramètre"] = label
        frame["Valeur"] = frame["value"] * (100 if parameter == "recycle_fraction" else 1)
        frame["K₂SO₄ (kg/h)"] = frame["k2so4_kg_h"]
        frame["Purge (kg/h)"] = frame["purge_kg_h"]
        study_frames.append(frame)
    study = pd.concat(study_frames, ignore_index=True)
    selected = st.selectbox("Paramètre à afficher", study["Paramètre"].unique())
    selected_study = study[study["Paramètre"] == selected]
    fig = px.line(
        selected_study,
        x="Valeur",
        y="K₂SO₄ (kg/h)",
        markers=True,
        title=f"Effet de {selected} sur la production",
    )
    show(fig)
    st.dataframe(selected_study[["Valeur", "K₂SO₄ (kg/h)", "Purge (kg/h)"]].round(4), width="stretch", hide_index=True)

with tab4:
    st.markdown("### Équation chimique utilisée")
    st.latex(r"K_2SO_4\cdot MgSO_4\cdot 6H_2O + 2KCl \rightarrow 2K_2SO_4 + MgCl_2 + 6H_2O")
    st.markdown(
        """
**Hypothèses du modèle Python**
- Réaction globale représentée par une stœchiométrie unique.
- Avancement calculé à partir du réactif limitant et de la fraction de l'avancement maximal choisie dans l'interface.
- Séparation idéale : tout le K₂SO₄ formé est envoyé au produit.
- La liqueur mère est répartie entre purge et recyclage selon la fraction choisie.
- Le recyclage est traité comme une boucle interne au bilan global ; il ne modifie pas l'avancement chimique calculé à partir des alimentations fraîches.

**Limites à signaler dans le rapport**
- Le cas de base ne calcule pas la solubilité, la sursaturation, la nucléation ni la croissance cristalline.
- Les modules de thermodynamique et de cristallisation sont génériques et nécessitent des données validées.
- Le classeur signale que le package Raoult's Law de la simulation DWSIM ne décrit pas correctement la cristallisation ionique.
- Les données DWSIM de référence proviennent de lectures manuelles de captures, et non d'exports directs.
- Les hypothèses de 44,1 kg/h d'eau et de 50 % de recyclage sont celles du groupe.
"""
    )
    st.markdown(
        "**Source de données :** classeur `Resultats_Simulation_DWSIM_K2SO4.xlsx`, "
        "feuilles `Constantes`, `Resume`, `Theorie_vs_DWSIM` et `Limites_Sources`."
    )

st.divider()
st.caption(
      "Projet académique — Simulation comparative DWSIM / Python | "
    "Groupe G03 – Sulfate de potassium (K₂SO₄)  \n"
    "Réalisé par : Aicha ABOUZIA et Nouhaila HAJJAJE  \n"
    "Les résultats sont indicatifs et dépendent des hypothèses renseignées."
)
