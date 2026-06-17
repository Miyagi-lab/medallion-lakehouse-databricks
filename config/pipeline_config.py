BASE_PATH = "/Volumes/workspace/default/nyc_taxi_data"

# --- layer paths (Medallion Architecture) ---

BRONZE_PATH = F"{BASE_PATH}/bronze"
SILVER_PATH = F"{BASE_PATH}/silver"
GOLD_PATH = F"{BASE_PATH}/gold"

# --- Source data (NYC Taxi - free Parqurtet) ---

SOURCE_BASE_URL = "https://d37ci6vzurychx.cloudfront.net/trip-data"
SOURCE_FILE = "yellow_tripdata_2024-03.parquet"
SOURCE_PATH = F"{SOURCE_BASE_URL}/{SOURCE_FILE}"

# --- Delta tables names  ---
SILVER_TABLE = "default.silver_nyc_taxi"
GOLD_TABLE = "default.gold_nyc_taxi_summary"

# --- Pipel settings --------------------------
PIPELINE = {
    "source_year": "2024",
    "source_month": "03",
    "write_mode": "overwrite"
    
}

# --- Setup verification ---
print("BASE_PATH:", BASE_PATH)
print("BRONZE_PATH:", BRONZE_PATH)
print("SILVER_PATH:", SILVER_PATH)
print("GOLD_PATH:", GOLD_PATH)
print("SOURCE_PATH:", SOURCE_PATH)
print("SILVER_TABLE:", SILVER_TABLE)
print("GOLD_TABLE:", GOLD_TABLE)
print("PIPELINE:", PIPELINE)

# ── Weather config (Open Meteo API) ──────────────────────────
# STUDY NOTE:
#   Open Meteo is a free weather API — no key needed.
#   We use the "archive" endpoint for historical data.
#   NYC coordinates: lat=40.7128, lon=-74.0060
#   Weather grain = daily — matches Gold's pickup_date grain.
#   PRO: Free, no auth, reliable
#   CON: City-level only — can't get per-neighbourhood weather

WEATHER_BRONZE_PATH = f"{BASE_PATH}/bronze/weather"
WEATHER_SILVER_PATH = f"{BASE_PATH}/silver/weather"

WEATHER_API_BASE = "https://archive-api.open-meteo.com/v1/archive"

WEATHER_CONFIG = {
    "latitude":   "40.7128",
    "longitude":  "-74.0060",
    "timezone":   "America/New_York",
    "daily_vars": [
        "temperature_2m_max",
        "temperature_2m_min",
        "precipitation_sum",
        "snowfall_sum",
        "windspeed_10m_max",
        "weathercode"
    ]
}

WEATHER_TABLE  = "default.silver_weather"
GOLD_ENRICHED_TABLE = "default.gold_nyc_taxi_weather"