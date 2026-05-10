import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def perform_eda(data_path):
    print("Performing Exploratory Data Analysis...")
    df = pd.read_csv(data_path)

    # 1. Basic Stats
    print("\n--- Dataset Info ---")
    print(df.info())
    print("\n--- Summary Statistics ---")
    print(df.describe())

    # 2. Visualization: Population Distribution
    plt.figure(figsize=(10, 6))
    sns.histplot(df['2022_population'], kde=True) # Assuming column 1 is population
    plt.title("Population Distribution")
    plt.savefig("visuals/population_distribution.png")
    plt.close()

    # 3. Visualization: Top 10 Most Populated Countries
    plt.figure(figsize=(12, 8))
    top_10 = df.nlargest(10, "2022_population")
    sns.barplot(x=top_10['country/territory'], y=top_10["2022_population"])
    plt.xticks(rotation=45)
    plt.title("Top 10 Most Populated Countries")
    plt.savefig("visuals/top_10_population.png")
    plt.close()

    print("Visuals saved to /visuals folder.")

if __name__ == "__main__":
    CLEAN_DATA = "Data/world_population_cleaned.csv"
    if os.path.exists(CLEAN_DATA):
        perform_eda(CLEAN_DATA)
    else:
        print("Cleaned data not found. Please run data_cleaning.py first.")
