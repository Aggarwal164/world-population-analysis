import pandas as pd
import numpy as np
import os

def clean_data(input_path, output_path):
    print("Loading data...")
    df = pd.read_csv(input_path)

    # Handle missing values
    df = df.ffill()

    # Standardize column names
    df.columns = [col.lower().replace(' ', '_') for col in df.columns]

    # Remove duplicates
    df = df.drop_duplicates()

    # Data type conversion
    # Assume population columns are numeric
    pop_cols = [col for col in df.columns if 'population' in col]
    for col in pop_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    print(f"Cleaned data saved to {output_path}")
    df.to_csv(output_path, index=False)

if __name__ == "__main__":
    RAW_DATA = "Data/world_population.csv"
    CLEAN_DATA = "Data/world_population_cleaned.csv"

    if os.path.exists(RAW_DATA):
        clean_data(RAW_DATA, CLEAN_DATA)
    else:
        print(f"Error: Raw data file not found at {RAW_DATA}")
