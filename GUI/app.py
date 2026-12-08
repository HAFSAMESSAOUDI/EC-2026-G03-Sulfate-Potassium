
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path
import io

st.set_page_config(page_title="K₂SO₄ | Simulation Python", page_icon="⚗️", layout="wide")

# Données issues du classeur Resultats_Simulation_DWSIM_K2SO4.xlsx
MW = {"Eau": 18.0153, "KCl": 74.55, "K2SO4": 174.26, "MgCl2": 95.21, "Schoenite": 402.7218}
DWSIM_REF = {
    "Schoénite fraîche (kg/h)": 100.0,
    "KCl frais (kg/h)": 37.0,
    "Eau d'appoint (kg/h)": 44.1,
    "Conversion schoénite (%)": 99.9354153958007,
    "K2SO4 produit (kg/h)": 86.48893231199999,
    "Purge (kg/h)": 94.61959746343696,
    "MgCl2 dans purge (% massique)": 24.973512846944658,
    "Liqueur mère avant splitter (kg/h)": 189.23919492687392,
    "Écart bilan global (%)": 0.004709980914939193,
    "Taux recyclage": 0.5,
}

def simulate(schoenite, kcl, water, conversion_pct, recycle):
    """Modèle stœchiométrique global simplifié, avec séparation idéale et splitter."""
    c = conversion_pct / 100.0
    n_s = schoenite / MW["Schoenite"]       # kmol/h
    n_k = kcl / MW["KCl"]                   # kmol/h
    xi_max = min(n_s, n_k / 2.0)
    xi = xi_max * c

    # Réaction : Schoenite + 2 KCl -> 2 K2SO4 + MgCl2 + 6 H2O
    k2so4 = 2.0 * xi * MW["K2SO4"]
    mgcl2 = xi * MW["MgCl2"]
    water_out = water + 6.0 * xi * MW["Eau"]
    schoenite_unreacted = max(0.0, schoenite - xi * MW["Schoenite"])
    kcl_unreacted = max(0.0, kcl - 2.0 * xi * MW["KCl"])

    # Courant net vers purge : bilan global frais, le recyclage est interne.
    purge_components = {
        "Eau": water_out,
        "KCl": kcl_unreacted,
        "K2SO4": 0.0,
        "MgCl2": mgcl2,
        "Schoénite": schoenite_unreacted,
    }
    purge_net = sum(purge_components.values())
    mother_total = purge_net / max(1e-9, (1.0 - recycle))
    recycle_total = mother_total * recycle
    purge_total = mother_total * (1.0 - recycle)

    # Composition du courant mère conservée lors du partage idéal.
    factor = mother_total / purge_net if purge_net > 0 else 0.0
    mother_components = {k: v * factor for k, v in purge_components.items()}
    purge_split = {k: v * (1.0 - recycle) for k, v in mother_components.items()}
    recycle_split = {k: v * recycle for k, v in mother_components.items()}

    total_fresh = schoenite + kcl + water
    total_outputs = k2so4 + purge_total
    balance_error = total_fresh - total_outputs
    balance_pct = (balance_error / total_fresh * 100.0) if total_fresh else 0.0
    mg_pct = (purge_components["MgCl2"] / purge_net * 100.0) if purge_net else 0.0
    conversion_s = (xi / n_s * 100.0) if n_s else 0.0
    limiting = "Schoénite" if n_s <= n_k / 2.0 else "KCl"

    return {
        "xi": xi, "xi_max": xi_max, "limiting": limiting,
        "product": k2so4, "purge": purge_total, "mother": mother_total,
        "recycle": recycle_total, "mg_pct": mg_pct,
        "conversion": conversion_s, "balance_error": balance_error,
        "balance_pct": balance_pct, "total_fresh": total_fresh,
        "total_outputs": total_outputs, "purge_components": purge_components,
        "mother_components": mother_components, "purge_split": purge_split,
        "recycle_split": recycle_split, "water_product_side": water_out,
        "mgcl2": mgcl2, "schoenite_unreacted": schoenite_unreacted,
        "kcl_unreacted": kcl_unreacted
    }

st.title("⚗️ Simulation Python — Cristallisation du sulfate de potassium")
st.caption("Voie A : conversion de la schoénite par KCl • Modèle simplifié dérivé du classeur DWSIM fourni")

with st.sidebar:
    st.header("Paramètres opératoires")
    schoenite = st.number_input("Schoénite fraîche (kg/h)", min_value=0.0, value=100.0, step=5.0)
    kcl = st.number_input("KCl frais (kg/h)", min_value=0.0, value=37.0, step=1.0)
    water = st.number_input("Eau d'appoint (kg/h)", min_value=0.0, value=44.1, step=5.0)
    conversion = st.slider("Conversion de la schoénite (%)", 0.0, 100.0, 99.9354, 0.01)
    recycle = st.slider("Fraction recyclée (%)", 0, 90, 50, 1) / 100.0
    st.divider()
    st.caption("Masses molaires (g/mol) reprises de la feuille Constantes du classeur.")
    with st.expander("Afficher les constantes"):
        for name, value in MW.items():
            st.write(f"{name} : **{value:g}**")

res = simulate(schoenite, kcl, water, conversion, recycle)

st.subheader("Résultats principaux")
c1, c2, c3, c4 = st.columns(4)
c1.metric("K₂SO₄ produit", f"{res['product']:.3f} kg/h")
c2.metric("Conversion calculée", f"{res['conversion']:.3f} %")
c3.metric("Purge", f"{res['purge']:.3f} kg/h")
c4.metric("MgCl₂ dans la purge", f"{res['mg_pct']:.3f} %")

st.info(f"Réactif limitant selon la stœchiométrie : **{res['limiting']}**. Avancement maximal : {res['xi_max']:.5f} kmol/h.")

tab1, tab2, tab3, tab4 = st.tabs(["Bilan matière", "Comparaison DWSIM / Python", "Étude paramétrique", "Méthode & limites"])

with tab1:
    st.markdown("### Débits des courants calculés")
    streams = pd.DataFrame([
        {"Courant": "Alimentation fraîche", "Eau": water, "KCl": kcl, "K₂SO₄": 0.0, "MgCl₂": 0.0, "Schoénite": schoenite},
        {"Courant": "Produit K₂SO₄ (séparateur idéal)", "Eau": 0.0, "KCl": 0.0, "K₂SO₄": res["product"], "MgCl₂": 0.0, "Schoénite": 0.0},
        {"Courant": "Liqueur mère avant splitter", **{("K₂SO₄" if k=="K2SO4" else "MgCl₂" if k=="MgCl2" else "Schoénite" if k=="Schoénite" else k): v for k,v in res["mother_components"].items()}},
        {"Courant": "Purge", **{("K₂SO₄" if k=="K2SO4" else "MgCl₂" if k=="MgCl2" else "Schoénite" if k=="Schoénite" else k): v for k,v in res["purge_split"].items()}},
        {"Courant": "Recyclage", **{("K₂SO₄" if k=="K2SO4" else "MgCl₂" if k=="MgCl2" else "Schoénite" if k=="Schoénite" else k): v for k,v in res["recycle_split"].items()}},
    ]).fillna(0)
    streams["Total (kg/h)"] = streams[["Eau","KCl","K₂SO₄","MgCl₂","Schoénite"]].sum(axis=1)
    st.dataframe(streams.round(5), use_container_width=True, hide_index=True)
    st.markdown("### Vérification du bilan global")
    b1,b2,b3 = st.columns(3)
    b1.metric("Entrées fraîches", f"{res['total_fresh']:.4f} kg/h")
    b2.metric("Sorties nettes (produit + purge)", f"{res['total_outputs']:.4f} kg/h")
    b3.metric("Écart relatif", f"{res['balance_pct']:.4f} %")
    fig = px.bar(pd.DataFrame({"Courant":["Produit K₂SO₄","Purge","Recyclage interne"],"Débit (kg/h)":[res["product"],res["purge"],res["recycle"]]}), x="Courant", y="Débit (kg/h)", title="Répartition des débits")
    st.plotly_chart(fig, use_container_width=True)
    csv = streams.to_csv(index=False).encode("utf-8-sig")
    st.download_button("Télécharger les courants en CSV", csv, "courants_python_K2SO4.csv", "text/csv")

with tab2:
    st.markdown("### Référence DWSIM extraite de la feuille « Resume »")
    compare_rows = [
        ("K₂SO₄ produit (kg/h)", DWSIM_REF["K2SO4 produit (kg/h)"], res["product"]),
        ("Purge (kg/h)", DWSIM_REF["Purge (kg/h)"], res["purge"]),
        ("Liqueur mère (kg/h)", DWSIM_REF["Liqueur mère avant splitter (kg/h)"], res["mother"]),
        ("Conversion schoénite (%)", DWSIM_REF["Conversion schoénite (%)"], res["conversion"]),
        ("MgCl₂ purge (% massique)", DWSIM_REF["MgCl2 dans purge (% massique)"], res["mg_pct"]),
    ]
    comp = pd.DataFrame(compare_rows, columns=["Indicateur","DWSIM","Python"])
    comp["Écart Python-DWSIM (%)"] = np.where(comp["DWSIM"] != 0, (comp["Python"]-comp["DWSIM"])/comp["DWSIM"]*100, np.nan)
    st.dataframe(comp.round(5), use_container_width=True, hide_index=True)
    fig = px.bar(comp.melt(id_vars="Indicateur", value_vars=["DWSIM","Python"], var_name="Outil", value_name="Valeur"), x="Indicateur", y="Valeur", color="Outil", barmode="group", title="Comparaison des résultats")
    st.plotly_chart(fig, use_container_width=True)
    st.warning("Les valeurs DWSIM sont des références recopiées manuellement depuis les captures d'écran, comme indiqué dans le classeur ; elles ne constituent pas un export CSV natif. L'écart observé doit être interprété avec les limites du modèle.")
    st.download_button("Télécharger la comparaison CSV", comp.to_csv(index=False).encode("utf-8-sig"), "comparaison_DWSIM_Python.csv", "text/csv")

with tab3:
    st.markdown("### Influence des paramètres sur la production de K₂SO₄")
    st.caption("Chaque courbe fait varier un seul paramètre, les autres étant maintenus à leur valeur actuelle.")
    n = 21
    water_values = np.linspace(max(0, water*0.2), max(1, water*2), n)
    recycle_values = np.linspace(0, 0.9, n)
    kcl_values = np.linspace(max(0, kcl*0.5), max(1, kcl*1.5), n)
    rows=[]
    for v in water_values:
        rr=simulate(schoenite,kcl,float(v),conversion,recycle)
        rows.append({"Paramètre":"Eau d'appoint (kg/h)","Valeur":v,"K₂SO₄ (kg/h)":rr["product"],"Purge (kg/h)":rr["purge"]})
    for v in recycle_values:
        rr=simulate(schoenite,kcl,water,conversion,float(v))
        rows.append({"Paramètre":"Taux de recyclage (%)","Valeur":v*100,"K₂SO₄ (kg/h)":rr["product"],"Purge (kg/h)":rr["purge"]})
    for v in kcl_values:
        rr=simulate(schoenite,float(v),water,conversion,recycle)
        rows.append({"Paramètre":"KCl (kg/h)","Valeur":v,"K₂SO₄ (kg/h)":rr["product"],"Purge (kg/h)":rr["purge"]})
    study=pd.DataFrame(rows)
    selected=st.selectbox("Paramètre à afficher",study["Paramètre"].unique())
    ss=study[study["Paramètre"]==selected]
    fig=px.line(ss,x="Valeur",y="K₂SO₄ (kg/h)",markers=True,title=f"Effet de {selected} sur la production")
    st.plotly_chart(fig,use_container_width=True)
    st.dataframe(ss.round(4),use_container_width=True,hide_index=True)

with tab4:
    st.markdown("### Équation chimique utilisée")
    st.latex(r"K_2SO_4\\cdot MgSO_4\\cdot 6H_2O + 2KCl \\rightarrow 2K_2SO_4 + MgCl_2 + 6H_2O")
    st.markdown("""
**Hypothèses du modèle Python**
- Réaction globale représentée par une stœchiométrie unique.
- Avancement calculé à partir du réactif limitant et d'une conversion imposée.
- Séparation idéale : tout le K₂SO₄ formé est envoyé au produit.
- La liqueur mère est répartie entre purge et recyclage selon la fraction choisie.
- Le recyclage est traité comme une boucle interne au bilan global ; il ne modifie pas l'avancement chimique calculé à partir des alimentations fraîches.

**Limites à signaler dans le rapport**
- Le modèle ne calcule pas la solubilité, la sursaturation, la nucléation ni la croissance cristalline.
- Il ne remplace pas un modèle électrolytique eNRTL ou un modèle de précipitation.
- Le classeur signale que le package Raoult's Law de la simulation DWSIM ne décrit pas correctement la cristallisation ionique.
- Les données DWSIM de référence proviennent de lectures manuelles de captures, et non d'exports directs.
- Les hypothèses de 44,1 kg/h d'eau et de 50 % de recyclage sont celles du groupe.
""")
    st.markdown("**Source de données :** classeur `Resultats_Simulation_DWSIM_K2SO4.xlsx`, feuilles `Constantes`, `Resume`, `Theorie_vs_DWSIM` et `Limites_Sources`.")

st.divider()
st.caption("Projet académique — Simulation comparative DWSIM / Python • Les résultats sont indicatifs et dépendent des hypothèses renseignées.")
