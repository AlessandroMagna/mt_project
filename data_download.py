import pandas as pd
import numpy as np
import yfinance as yf
import json
import os
from datetime import datetime
import utils as UTILS


# Carica configurazione
with open("config.json", "r") as f:
    config = json.load(f)

forex_pairs = config.get("forex_pairs", [])
timeframe = config.get("timeframe")
start_date = config.get("start_date")
end_date = config.get("end_date")

# Controllo date
try:
    datetime.strptime(start_date, "%Y-%m-%d")
    datetime.strptime(end_date, "%Y-%m-%d")
except ValueError:
    print("Formato data non valido. Usa YYYY-MM-DD.")

# Scarica ogni pair
for pair in forex_pairs:
    UTILS.download_forex_pair(pair, start_date, end_date, timeframe)

