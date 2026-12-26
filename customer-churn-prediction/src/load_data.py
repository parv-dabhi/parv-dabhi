from pathlib import Path
import pandas as pd


def load_customer_data():
    project_dir = Path(__file__).resolve().parent.parent
    dataset_path = project_dir / "data" / "Telco-Customer-Churn.csv"

    if not dataset_path.exists():
        raise FileNotFoundError(f"Dataset not found: {dataset_path}")

    df = pd.read_csv(dataset_path,na_values=["",""])
    df["TotalCharge"] = pd.to_numeric(df["TotalCharges"], errors="coerce")

    if df.empty:
        raise ValueError("The dataset is empty.")

    if "Churn" not in df.columns:
        raise ValueError("Churn target column is missing.")

    print("Dataset loaded successfully!")
    print(f"\nDataset shape: {df.shape}")

    print("\nFirst 5 records:")
    print(df.head())

    print("\nDataset Information:")
    df.info()

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nChurn Distribution:")
    print(df["Churn"].value_counts())

    return df


if __name__ == "__main__":
    customer_data = load_customer_data()