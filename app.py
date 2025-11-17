import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configuración de la página
st.set_page_config(page_title="Dashboard EV — IEA Global", layout="wide")

st.title("🔌 Dashboard Global de Vehículos Eléctricos")
st.markdown("Análisis basado en el dataset IEA Global EV Data (2024).")

# Subir archivo
archivo = st.file_uploader("Subí el archivo CSV (ev_sales.csv)", type="csv")

if archivo:
    df = pd.read_csv(archivo)

    # Clasificar macro-regiones
    north_america = ["USA", "Canada"]
    latin_america = ["Brazil", "Mexico", "Chile", "Colombia", "Costa Rica"]
    europe = [
        "Austria","Belgium","Bulgaria","Croatia","Cyprus","Czech Republic","Denmark","EU27",
        "Estonia","Finland","France","Germany","Greece","Hungary","Iceland","Ireland","Italy",
        "Latvia","Lithuania","Luxembourg","Netherlands","Norway","Poland","Portugal","Romania",
        "Slovakia","Slovenia","Spain","Sweden","Switzerland","United Kingdom","Turkiye"
    ]
    asia = ["China", "India", "Japan", "Korea", "Israel", "Seychelles", "United Arab Emirates"]

    def clasificar(pais):
        if pais in north_america: return "North America"
        if pais in latin_america: return "Latin America"
        if pais in europe: return "Europe"
        if pais in asia: return "Asia"
        return None

    df["macro_region"] = df["region"].apply(clasificar)
    df_clean = df[df["macro_region"].notna()]

    st.subheader("📌 Dataset cargado")
    st.dataframe(df_clean.head())

    # Filtros
    año = st.slider("Seleccioná el año", int(df_clean["year"].min()), int(df_clean["year"].max()), int(df_clean["year"].max()))

    df_year = df_clean[(df_clean["year"] == año)]

    # Ventas EV por macro-región
    st.subheader(f"🚗 Ventas EV por Macro-Región ({año})")

    df_sales = df_year[df_year["parameter"] == "EV sales"]
    ventas_macro = df_sales.groupby("macro_region")["value"].sum() / 1_000_000

    fig, ax = plt.subplots(figsize=(8,4))
    ventas_macro.plot(kind="bar", ax=ax, color=["#1f77b4","#ff7f0e","#2ca02c","#d62728"])
    ax.set_ylabel("Millones de vehículos")
    ax.set_title("Ventas EV por Macro-Región")
    st.pyplot(fig)

    # Participación EV (share)
    st.subheader(f"📈 Participación EV en Ventas ({año})")

    df_share = df_year[df_year["parameter"] == "EV sales share"]
    share_macro = df_share.groupby("macro_region")["value"].mean()

    fig2, ax2 = plt.subplots(figsize=(8,4))
    share_macro.plot(kind="bar", ax=ax2, color=["#4c72b0","#dd8452","#55a868","#c44e52"])
    ax2.set_ylabel("%")
    ax2.set_title("Participación EV por Macro-Región")
    st.pyplot(fig2)
