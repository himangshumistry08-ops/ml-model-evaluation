import os
from sklearn.datasets import fetch_california_housing

def save_dataset():
    # Fetch California Housing dataset as Pandas DataFrame
    housing = fetch_california_housing(as_frame=True)
    df = housing.frame

    # Ensure data directory exists
    os.makedirs("data", exist_ok=True)
    
    # Save to data/housing_data.csv
    file_path = "data/housing_data.csv"
    df.to_csv(file_path, index=False)
    print(f"Dataset saved successfully to {file_path} ({df.shape[0]} rows, {df.shape[1]} columns)")

if __name__ == "__main__":
    save_dataset()