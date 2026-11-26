
import os, pandas as pd
import requests
from dotenv import load_dotenv

load_dotenv('.env.secrets')
API_KEY = os.getenv("API_KEY")

url = "https://www.alphavantage.co/query"

entreprises = {
    "Siemens Energy": "ENR.DEX"
}


for nom, ticker in entreprises.items():

    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": ticker,
        "outputsize": "compact", #retrieve only the last 100 data points
        "apikey": API_KEY
    }

    response = requests.get(url, params=params, timeout=30)
    data = response.json()

    print(f"\n--- {nom} ---")

    if "Time Series (Daily)" in data:  #check if the key Time Series (Daily) exists in the dict
        df = pd.DataFrame.from_dict(
            data["Time Series (Daily)"],
            orient="index" #The keys of dict becomes rows rather than columns
        )

        df.index = pd.to_datetime(df.index)
        df = df.sort_index()

        print(df.head())
        print(f"\nNombre de lignes : {len(df)}")

    else:
        print(data)
