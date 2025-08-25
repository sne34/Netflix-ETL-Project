import pandas as pd
import os

# Use a raw string or quotes properly for Windows path
raw_path = r"C:\Users\sneha\Downloads\netflix_titles.csv.zip"
interim_path = os.path.join('data', 'interim', 'netflix_interim.csv')

# Extract
df = pd.read_csv(raw_path, compression='zip')  # since it's a zipped CSV

# Save to interim folder
df.to_csv(interim_path, index=False)

print("Extraction complete! Number of rows:", len(df))

