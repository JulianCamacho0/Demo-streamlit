import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# =========================
# SOLUCIÓN: Iris Filtro + Resumen + Histograma
# =========================

st.set_page_config(page_title="Reto Iris (Solución)", layout="wide")
st.title("🌸 Reto: Iris Filtro + Resumen + Histograma")
st.caption("Filtra el dataset y muestra métricas + tabla + descarga + histograma")


@st.cache_data
def load_data() -> pd.DataFrame:
    return pd.read_csv("data/iris.csv")

df = load_data()

#Sidebar header
st.sidebar.header("Filtro")

#Sidebar species
species_options = df["species"].dropna().unique().tolist()
species_selected = st.sidebar.selectbox("Especie", options=species_options)

# Columnas numéricas 
numeric_cols = [c for c in df.columns if c != "species"]
num_col = st.sidebar.selectbox("Columna numérica", options=numeric_cols)

# Slider de rango para la columna numérica seleccionada
vmin = float(df[num_col].min())
vmax = float(df[num_col].max())

rango = st.sidebar.slider(
    f"Rango para {num_col}",
    min_value=vmin,
    max_value=vmax,
    value=(vmin, vmax)
)

# --- Aplicar filtros ---
df_f = df.copy()

df_f = df_f[(df_f[num_col] >= rango[0]) & (df_f[num_col] <= rango[1])]

# --- Salida: métricas + tabla + histograma ---
st.subheader("✅ Resultados")

st.dataframe(df_f[df_f['species']==species_selected].head(20), use_container_width=True, hide_index=True)

# ✅ NUEVO: Histograma con matplotlib
st.subheader("📊 Histograma")

# Manejo de nulos
serie = df_f[num_col].dropna()

if serie.empty:
    st.info("No hay datos para graficar (la columna quedó vacía o con nulos tras el filtrado).")
else:
    fig, ax = plt.subplots()
    ax.hist(serie)
    ax.set_title(f"Histograma de {num_col} ({species_selected})")
    ax.set_xlabel(num_col)
    ax.set_ylabel("Frecuencia")
    st.pyplot(fig)


