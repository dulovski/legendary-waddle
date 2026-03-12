import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt

st.set_page_config(page_title="Dashboard", layout="wide")
st.title("Sleep, Screen Time and Stress Analysis")

# ── Încărcare date ────────────────────────────────────────────────
fisier = st.file_uploader("Încarcă fișierul CSV", type=["csv"])

if fisier is None:
    st.info("Încarcă un fișier CSV pentru a continua.")
    st.stop()

df = pd.read_csv(fisier)

# ── Statistici generale ───────────────────────────────────────────
col1, col2, col3 = st.columns(3)
col1.metric("Total înregistrări", len(df))
col2.metric("Coloane", len(df.columns))
col3.metric("Nivel stres mediu", round(df["stress_level"].mean()))

st.dataframe(df.head(15), use_container_width=True)

# ── Filtre în sidebar ─────────────────────────────────────────────
st.sidebar.header("Filtre")

optiuni = df["occupation"].unique().tolist()
selectie = st.sidebar.multiselect("Filtru", optiuni, default=optiuni)
df_filtrat = df[df["occupation"].isin(selectie)]

# ── Grafic 1 — Plotly ─────────────────────────────────────────────
st.subheader("Grafic 1")

fig = px.bar(
    df_filtrat.groupby("occupation")["stress_level"].mean().reset_index(),
    x="occupation",
    y="stress_level",
    color="occupation",
    title="Nivel de stres mediu in functie de profesie"
)
st.plotly_chart(fig, use_container_width=True)

# ── Grafic 2 — Matplotlib ─────────────────────────────────────────
st.subheader("Grafic 2")

fig2, ax = plt.subplots(figsize=(9, 4))
ax.hist(df_filtrat["stress_level"].dropna(), bins=10, color="#ff5c00", edgecolor="black")
ax.set_title("Distribuția nivelului de stres")
ax.set_xlabel("Nivel stres")
ax.set_ylabel("Numar persoane")
st.pyplot(fig2)
plt.close(fig2)