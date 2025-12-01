# src/config.py

from pathlib import Path

# Base paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = Path("../data/raw")
RAW_DATA_DIR = DATA_DIR / "raw"
INTERIM_DATA_DIR = DATA_DIR / "interim"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
RAW_CSV_PATH = DATA_DIR / "yellow_tripdata_2016-03.csv"


lat_min = 40.8035
lat_max = 40.8115
lon_min = -73.9666
lon_max = -73.9586

COLUMBIA_BBOX = {
    "lat_min": lat_min,
    "lat_max": lat_max,
    "lon_min": lon_min,
    "lon_max": lon_max,
}

TIME_BUCKET_MINUTES = 60

grid_resolution = 20
GRID_ROWS = grid_resolution
GRID_COLS = grid_resolution
