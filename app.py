
import streamlit as st
import plotly.express as px

from main import fetch_stock_data, calculate_volatility


# Configuration de la page
st.set_page_config(
    page_title="Stock Volatility Dashboard",
    page_icon="📈",
    layout="wide"
)


# Entreprises proposées dans le test
ENTREPRISES = {
    "Siemens Energy": "ENR.DEX",
    "SMA Solar Technology": "S92.DEX"
}


# En-tête
st.title("Stock Volatility Dashboard")
st.caption("Analyse de la volatilité des marchés financiers")

st.divider()


# Sélection de l'entreprise
entreprise = st.selectbox(
    "Sélectionner une entreprise",
    options=list(ENTREPRISES.keys())
)

ticker = ENTREPRISES[entreprise]

st.subheader(f"{entreprise} · {ticker}")


# Récupération et calcul des données
df = fetch_stock_data(ticker)

df, current_volatility, historical_percentile = (
    calculate_volatility(df)
)


# Calcul des indicateurs complémentaires
latest_price = df["4. close"].iloc[-1]

price_20_days_ago = df["4. close"].iloc[-21]

price_variation = (
    (latest_price / price_20_days_ago) - 1
) * 100


# Indicateurs principaux
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Dernier cours de clôture",
    f"{latest_price:.2f}"
)

col2.metric(
    "Variation sur 20 jours",
    f"{price_variation:+.2f}%"
)

col3.metric(
    "Volatilité sur 20 jours",
    f"{current_volatility:.2f}%"
)

col4.metric(
    "Percentile historique",
    f"{historical_percentile:.1f}%"
)


st.divider()


# Graphique du cours de clôture
st.subheader("Évolution du cours de l'action")

fig_price = px.line(
    df,
    x=df.index,
    y="4. close",
    labels={
        "x": "Date",
        "4. close": "Cours de clôture"
    },
    template="plotly_white"
)

fig_price.update_traces(
    line=dict(width=2.5),
    hovertemplate="%{x|%d/%m/%Y}<br>Cours : %{y:.2f}<extra></extra>"
)

fig_price.update_layout(
    height=380,
    margin=dict(l=10, r=10, t=20, b=10),
    hovermode="x unified"
)

st.plotly_chart(fig_price, use_container_width=True)


# Graphique de la volatilité
st.subheader("Évolution de la volatilité sur 20 jours")

fig_volatility = px.line(
    df,
    x=df.index,
    y="volatility_20d",
    labels={
        "x": "Date",
        "volatility_20d": "Volatilité (%)"
    },
    template="plotly_white"
)

fig_volatility.update_traces(
    line=dict(width=2.5),
    hovertemplate="%{x|%d/%m/%Y}<br>Volatilité : %{y:.2f}%<extra></extra>"
)

fig_volatility.update_layout(
    height=380,
    margin=dict(l=10, r=10, t=20, b=10),
    hovermode="x unified"
)

st.plotly_chart(fig_volatility, use_container_width=True)


# Interprétation du niveau de volatilité
st.subheader("Analyse de la volatilité")

if historical_percentile >= 95:
    st.warning(
        "La volatilité actuelle est très élevée par rapport à son historique."
    )
elif historical_percentile >= 75:
    st.info(
        "La volatilité actuelle est élevée par rapport à son historique."
    )
elif historical_percentile >= 25:
    st.success(
        "La volatilité actuelle se situe dans une zone habituelle."
    )
else:
    st.success(
        "La volatilité actuelle est faible par rapport à son historique."
    )


# Informations sur les données
st.caption(
    f"Données quotidiennes · Dernière observation : "
    f"{df.index[-1].strftime('%d/%m/%Y')} · Source : Alpha Vantage"
)
