# src/data_loader.py

from pathlib import Path
import pandas as pd

from .config import RAW_CSV_PATH

def load_raw_taxi(nrows=None, parse_dates=True) -> pd.DataFrame:
    parse_cols = ["tpep_pickup_datetime", "tpep_dropoff_datetime"] if parse_dates else None
    df = pd.read_csv(RAW_CSV_PATH, nrows=nrows, parse_dates=parse_cols)
    return df
