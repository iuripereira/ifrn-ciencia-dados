"""Dashboard de emissões de CO₂ — Aula 17 (Análise e Ciência de Dados · IFRN).

Rodar:  streamlit run app_dashboard_co2.py
Dados:  Our World in Data — CO₂ and Greenhouse Gas Emissions (CC BY 4.0), recorte em dados/owid_co2_selecao.csv
"""
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Emissões de CO₂ — Brasil e mundo", page_icon="🌎", layout="wide")

PT = {"Brazil": "Brasil", "World": "Mundo", "China": "China", "United States": "EUA", "India": "Índia", "Russia": "Rússia",
      "Indonesia": "Indonésia", "Germany": "Alemanha", "Japan": "Japão", "Democratic Republic of Congo": "RD Congo",
      "Argentina": "Argentina", "Mexico": "México", "South Africa": "África do Sul", "United Kingdom": "Reino Unido",
      "France": "França", "Canada": "Canadá"}
METRICAS = {
    "Total incluindo uso da terra (Mt)": "co2_including_luc",
    "Só fóssil e indústria (Mt)": "co2",
    "Uso da terra / desmatamento (Mt)": "land_use_change_co2",
    "Por pessoa, incluindo uso da terra (t)": "co2_including_luc_per_capita",
    "Por pessoa, só fóssil (t)": "co2_per_capita",
}


@st.cache_data
def carregar():
    df = pd.read_csv("dados/owid_co2_selecao.csv")
    df["país"] = df["country"].map(PT)
    return df


df = carregar()

# ---------------- Barra lateral: filtros ----------------
st.sidebar.header("Filtros")
pais = st.sidebar.selectbox("País em destaque", sorted(df["país"].unique()), index=sorted(df["país"].unique()).index("Brasil"))
comparar = st.sidebar.multiselect("Comparar com", [p for p in sorted(df["país"].unique()) if p != pais], default=["Indonésia", "Rússia", "Alemanha"])
metrica_nome = st.sidebar.radio("Métrica", list(METRICAS))
anos = st.sidebar.slider("Período", 1950, 2023, (1990, 2023))
st.sidebar.caption("Fonte: Our World in Data — CO₂ and GHG Emissions (CC BY 4.0). Dados até 2023.")

metrica = METRICAS[metrica_nome]
sel = df[df["year"].between(*anos)]
dp = sel[sel["país"] == pais].set_index("year")
ultimo = dp.index.max()

# ---------------- Cabeçalho e KPIs ----------------
st.title(f"🌎 Emissões de CO₂ — {pais}")
st.markdown("Quanto do CO₂ vem de **combustíveis fósseis** e quanto vem de **mudança de uso da terra** (desmatamento)?")

k1, k2, k3, k4 = st.columns(4)
k1.metric(f"Total com uso da terra ({ultimo})", f"{dp.loc[ultimo, 'co2_including_luc']:,.0f} Mt".replace(",", "."),
          f"{dp.loc[ultimo, 'co2_including_luc'] - dp.loc[ultimo - 1, 'co2_including_luc']:+,.0f} Mt vs. ano anterior".replace(",", "."),
          delta_color="inverse")
k2.metric("Só fóssil e indústria", f"{dp.loc[ultimo, 'co2']:,.0f} Mt".replace(",", "."))
pct_luc = 100 * dp.loc[ultimo, "land_use_change_co2"] / dp.loc[ultimo, "co2_including_luc"]
k3.metric("Parcela do uso da terra", f"{pct_luc:.0f}%")
k4.metric("t de CO₂ por pessoa (fóssil)", f"{dp.loc[ultimo, 'co2_per_capita']:.1f}".replace(".", ","))

# ---------------- Gráficos ----------------
c1, c2 = st.columns([3, 2])
with c1:
    st.subheader(f"{metrica_nome}: {pais} × comparação")
    dados_linha = sel[sel["país"].isin([pais] + comparar)]
    fig = px.line(dados_linha, x="year", y=metrica, color="país", labels={"year": "ano", metrica: metrica_nome, "país": ""})
    fig.for_each_trace(lambda t: t.update(line=dict(width=4)) if t.name == pais else t.update(line=dict(width=1.5)))
    fig.update_layout(height=420, margin=dict(l=10, r=10, t=10, b=10), legend=dict(orientation="h", y=-0.15, title=None), xaxis_title=None)
    st.plotly_chart(fig, width="stretch")
with c2:
    st.subheader(f"Composição — {pais}")
    comp = dp[["land_use_change_co2", "oil_co2", "gas_co2", "coal_co2"]].rename(columns={
        "land_use_change_co2": "uso da terra", "oil_co2": "petróleo", "gas_co2": "gás", "coal_co2": "carvão"}).reset_index()
    longo = comp.melt(id_vars="year", var_name="fonte", value_name="Mt")
    fig2 = px.area(longo, x="year", y="Mt", color="fonte", labels={"year": "ano"},
                   color_discrete_map={"uso da terra": "#D55E00", "petróleo": "#7f7f7f", "gás": "#a6a6a6", "carvão": "#4d4d4d"})
    fig2.update_layout(height=420, margin=dict(l=10, r=10, t=10, b=10), legend=dict(orientation="h", y=-0.15, title=None), xaxis_title=None)
    st.plotly_chart(fig2, width="stretch")

with st.expander("Definições e dados"):
    st.markdown("""
* **Fóssil e indústria (`co2`)**: carvão, petróleo, gás, cimento, queima em flare e outras fontes industriais.
* **Uso da terra (`land_use_change_co2`)**: emissões líquidas de mudança de uso da terra e florestas (principalmente desmatamento).
* **Total (`co2_including_luc`)**: soma das duas.
* Fonte: Our World in Data / Global Carbon Project. Licença CC BY 4.0.
""")
    st.dataframe(dp[["co2", "land_use_change_co2", "co2_including_luc", "co2_per_capita"]].round(1).sort_index(ascending=False))
