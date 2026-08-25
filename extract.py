"""
extract.py
-----------
Step 1 of the ETL pipeline: EXTRACT
Pulls weather forecast data for Phuket from the free Open-Meteo API
(no API key needed) and saves it as a raw JSON file for the next
step (transform.py) to use.
"""

import requests
import json
from datetime import datetime

# Phuket coordinates
LATITUDE = 7.8804
LONGITUDE = 98.3923

API_URL = (
    f"https://api.open-meteo.com/v1/forecast"
    f"?latitude={LATITUDE}&longitude={LONGITUDE}"
    f"&daily=temperature_2m_max,temperature_2m_min,precipitation_sum,windspeed_10m_max"
    f"&timezone=Asia%2FBangkok"
)


def extract_data():
    print("Fetching data from API...")
    response = requests.get(API_URL)

    if response.status_code != 200:
        raise Exception(f"API request failed with status code {response.status_code}")

    data = response.json()
    print("Successfully fetched weather forecast data.")
    return data


def save_raw_data(data, filename="raw_weather_data.json"):
    output = {
        "extracted_at": datetime.now().isoformat(),
        "location": "Phuket, Thailand",
        "data": data
    }

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"Raw data saved to {filename}")


if __name__ == "__main__":
    raw_data = extract_data()
    save_raw_data(raw_data)