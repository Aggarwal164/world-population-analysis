import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import joblib
import os

def train_population_model(data_path):
    print("Training Population Prediction Model...")
    df = pd.read_csv(data_path)

    # Simplified Feature Selection:
    # In a real scenario, use GDP, Area, etc.
    # For this starter, we'll use a dummy feature or index
    X = np.arange(len(df)).reshape(-1, 1)
    y = df['2022_population'].to_numpy() # Assuming population is index 1

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = LinearRegression()
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    print(f"MSE: {mean_squared_error(y_test, predictions)}")
    print(f"R2 Score: {r2_score(y_test, predictions)}")

    # Save the model
    joblib.dump(model, "models/pop_prediction_model.pkl")
    print("Model saved to /models folder.")

if __name__ == "__main__":
    CLEAN_DATA = "Data/world_population_cleaned.csv"
    if os.path.exists(CLEAN_DATA):
        train_population_model(CLEAN_DATA)
    else:
        print("Cleaned data not found. Please run data_cleaning.py first.")
