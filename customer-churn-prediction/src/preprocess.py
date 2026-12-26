import pandas as pd


def preprocess_data(df):

    # Create a copy of original data
    df = df.copy()

    # Remove duplicate records
    df = df.drop_duplicates()

    # Remove customer ID
    df = df.drop(columns=["customerID", "TotalCharge"])

    # Convert TotalCharges to numeric
    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"], errors="coerce"
    )

    # Fill missing values with median
    df["TotalCharges"] = df["TotalCharges"].fillna(
        df["TotalCharges"].median()
    )

    print("Data preprocessing completed!")

    print("\nRemaining Missing Values:")
    print(df.isnull().sum().sum())

    print("\nColumn Names:")
    print(df.columns.tolist())

    # Categorical Encoding
    df = pd.get_dummies(df, drop_first=True, dtype=int)

    print("\nCategorical Encoding Completed!")

    print("\nEncoded Dataset Shape:")
    print(df.shape)

    return df