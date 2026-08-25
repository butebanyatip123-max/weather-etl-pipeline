"""
transform.py
-----------
Step 2 of the ETL pipeline: TRANSFORM
Reads the raw weather JSON data, cleans it up, and converts it
into a tidy table (DataFrame) ready to be loaded into a database.
"""

import json
import pandas as pd


def load_raw_data(filename="raw_weather_data.json"):
    """Load the raw JSON file saved by extract.py."""
    with open(filename, "r", encoding="utf-8") as f:
        raw = json.load(f)
    print(f"Loaded raw data extracted at {raw['extracted_at']}")
    return raw


def transform_data(raw):
    """Convert the daily weather data into a clean pandas DataFrame."""
    daily = raw["data"]["daily"]

    df = pd.DataFrame({
        "date": daily["time"],
        "temp_max_c": daily["temperature_2m_max"],
        "temp_min_c": daily["temperature_2m_min"],
        "precipitation_mm": daily["precipitation_sum"],
        "windspeed_max_kmh": daily["windspeed_10m_max"],
    })

    # Convert date column to a proper datetime type
    df["date"] = pd.to_datetime(df["date"])

    # Add a column for the location, since we may add more cities later
    df["location"] = raw["location"]

    # Round numeric columns for cleaner display
    df = df.round({
        "temp_max_c": 1,
        "temp_min_c": 1,
        "precipitation_mm": 1,
        "windspeed_max_kmh": 1,
    })

    print(f"Transformed data into {len(df)} rows.")
    return df


def save_clean_data(df, filename="clean_weather_data.csv"):
    """Save the cleaned DataFrame to a CSV file."""
    df.to_csv(filename, index=False)
    print(f"Clean data saved to {filename}")


if __name__ == "__main__":
    raw = load_raw_data()
    df = transform_data(raw)
    save_clean_data(df)
    print(df)