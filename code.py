
import os, pandas as pd
import requests
from dotenv import load_dotenv

#configuration
load_dotenv('.env.secrets')
API_KEY = os.getenv("API_KEY")
API_URL = "https://www.alphavantage.co/query"
TICKER = "ENR.DEX" #Ticker for Siemens Energy

# Récupération des données boursières
def fetch_stock_data(symbol):

    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": symbol,
        "outputsize": "compact", #retrieve only the last 100 data points
        "apikey": API_KEY
    }

    response = requests.get(API_URL, params=params, timeout=30)
    data = response.json()

    df = pd.DataFrame.from_dict(
        data["Time Series (Daily)"],
        orient="index"
    )

    df.index = pd.to_datetime(df.index)
    df = df.sort_index()
    df = df.apply(pd.to_numeric)

    return df

# Calcul de la volatilité glissante sur 20 jours
def calculate_volatility(df):

    df["daily_return"] = df["4. close"].pct_change() * 100

    df["volatility_20d"] = (
        df["daily_return"]
        .rolling(window=20)
        .std()
    )

    return df



# Exécution
df = fetch_stock_data(TICKER)
df = calculate_volatility(df)

print(df[["4. close", "daily_return", "volatility_20d"]].tail())