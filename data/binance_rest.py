# data/binance_rest.py
import requests
from datetime import datetime


BASE_URL = "https://api.binance.com"


def get_klines(symbol, interval="1m", limit=200):
    url = "https://api.binance.com/api/v3/klines"
    params = {
        "symbol": symbol,
        "interval": "1h",
        "limit": 24
    }

    data = requests.get(url, params=params, timeout=10).json()

    times = []
    ohlc = []
    volumes = []

    for k in data:
        times.append(datetime.fromtimestamp(k[0] / 1000))
        ohlc.append((
            float(k[1]),  # open
            float(k[2]),  # high
            float(k[3]),  # low
            float(k[4]),  # close
        ))
        volumes.append(float(k[5]))  # base volume

    return times, ohlc, volumes
