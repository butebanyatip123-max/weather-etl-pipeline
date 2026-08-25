"""
load.py
-----------
Step 3 of the ETL pipeline: LOAD
Takes the cleaned weather data and loads it into a SQLite database,
appending new records each time the pipeline runs so we build up
a history of forecasts over time.
"""

import sqlite3
import pandas as pd


def load_clean_data(filename="clean_weather_data.csv"):
    """Load the cleaned CSV produced by transform.py."""
    df = pd.read_csv(filename)
    print(f"Loaded {len(df)} rows from {filename}")
    return df


def load_to_database(df, db_name="weather.db", table_name="phuket_forecast"):
    """Load the DataFrame into a SQLite database table."""
    conn = sqlite3.connect(db_name)

    df.to_sql(table_name, conn, if_exists="append", index=False)

    # Quick check: read back the row count in the table
    count = conn.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0]
    print(f"Loaded data into '{table_name}' table in {db_name}.")
    print(f"Table now contains {count} total rows.")

    conn.close()


if __name__ == "__main__":
    df = load_clean_data()
    load_to_database(df)
    