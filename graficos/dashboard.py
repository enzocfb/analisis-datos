import streamlit as st
import pandas as pd
from analytics import load_series, remove_outliers_percentile
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(layout="wide")

st.title("📊 Analizador de Distribución con Control de Outliers")

# =========================
# Inputs
# =========================

csv_file = st.file_uploader("Sube tu CSV")

column = st.text_input("Nombre de la columna numérica")

lower_pct = st.slider("Percentil inferior", 0.0, 0.2, 0.01, 0.01)
upper_pct = st.slider("Percentil superior", 0.8, 1.0, 0.99, 0.01)

apply_filter = st.checkbox("Aplicar eliminación de outliers", value=True)

# =========================
# Procesamiento
# =========================

if csv_file and column:

    df = pd.read_csv(csv_file)

    if column not in df.columns:
        st.error("La columna no existe en el CSV")
        st.stop()

    series = pd.to_numeric(df[column], errors="coerce").dropna()

    st.write("Registros originales:", len(series))

    if apply_filter:
        series = remove_outliers_percentile(series, lower_pct, upper_pct)
        st.write("Registros luego del filtro:", len(series))

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Histogram")
        fig, ax = plt.subplots()
        ax.hist(series, bins=20)
        st.pyplot(fig)
        plt.close(fig)

        st.subheader("Density")
        fig, ax = plt.subplots()
        sns.kdeplot(series, ax=ax)
        st.pyplot(fig)
        plt.close(fig)

    with col2:
        st.subheader("Boxplot")
        fig, ax = plt.subplots()
        sns.boxplot(x=series, ax=ax)
        st.pyplot(fig)
        plt.close(fig)

        st.subheader("Violin")
        fig, ax = plt.subplots()
        sns.violinplot(x=series, ax=ax)
        st.pyplot(fig)
        plt.close(fig)