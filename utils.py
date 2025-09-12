import pandas as pd
import numpy as np
import yfinance as yf
import json
import os
from datetime import datetime

# Funzione per scaricare un pair
def download_forex_pair(pair, start_date, end_date, timeframe, output_dir="data"):
    print(f"Scaricando dati per: {pair}")
    
    data = yf.download(pair, start=start_date, end=end_date, interval=timeframe)
    
    if data.empty:
        print(f"Nessun dato trovato per {pair}")
        return
    
    os.makedirs(output_dir, exist_ok=True)
    
    filename = os.path.join(output_dir, f"{pair.replace('=X','')}.csv")
    data.to_csv(filename)
    print(f"Dati salvati in {filename}")


