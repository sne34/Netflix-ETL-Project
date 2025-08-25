import pandas as pd
import sqlite3
import os

# Paths
processed_path = os.path.join('data', 'processed', r"C:\Users\sneha\Downloads\netflix_titles.csv.zip")
db_path = os.path.join('data', 'netflix.db')  # SQLite database

def load():
    # Read processed CSV
    df = pd.read_csv(processed_path)
    print(f"Processed data shape: {df.shape}")

    # Connect to SQLite database (creates if it doesn't exist)
    conn = sqlite3.connect(db_path)

    # Load data into 'netflix_titles' table
    df.to_sql('netflix_titles', conn, if_exists='replace', index=False)
    print(f"Data loaded into database: {db_path}")

    # Close connection
    conn.close()

if __name__ == "__main__":
    load()
