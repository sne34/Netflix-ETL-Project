import pandas as pd
import os

# Paths
interim_path = r"C:\Users\sneha\Downloads\netflix_titles.csv.zip"  # raw/interim CSV path
processed_path = os.path.join('data', 'processed', 'netflix_processed.csv')  # output path

# Read the interim CSV (if zipped, use compression='zip')
df = pd.read_csv(interim_path, compression='zip')

# Fill missing values
df = df.fillna({'country': 'Unknown', 'date_added': 'Unknown', 'rating': 'Unknown'})

# Convert 'date_added' to datetime
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# Extract numeric duration from strings like "90 min"
df['duration_int'] = df['duration'].str.extract(r'(\d+)').astype('float')


# Standardize 'type' column
df['type'] = df['type'].str.title()

# Save processed CSV
df.to_csv(processed_path, index=False)

print("Transformation complete! Number of rows:", len(df))

