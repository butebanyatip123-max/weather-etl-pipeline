# Weather ETL Pipeline

A simple ETL (Extract, Transform, Load) pipeline built in Python that
fetches daily weather forecast data for Phuket, Thailand from the
Open-Meteo API, cleans it, and stores it in a SQLite database.

## Pipeline Steps

1. **Extract** (`extract.py`) — Fetches raw daily forecast data from
   the Open-Meteo API and saves it as JSON.
2. **Transform** (`transform.py`) — Cleans the raw data using pandas:
   converts data types, rounds numeric values, and structures it into
   a tidy table.
3. **Load** (`load.py`) — Loads the cleaned data into a SQLite
   database table for storage and future querying.

## Tools Used

- Python
- pandas
- requests
- SQLite

## How to Run

\`\`\`bash
pip install requests pandas
python extract.py
python transform.py
python load.py
\`\`\`

## Data Source

[Open-Meteo API](https://open-meteo.com/) — free weather API, no key required.