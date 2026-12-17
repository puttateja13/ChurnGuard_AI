
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "telecom"
    / "WA_Fn-UseC_-Telco-Customer-Churn.csv"
)


def load_telecom_data(path=DATA_PATH):
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")

    return pd.read_csv(path)


if __name__ == "__main__":
    df = load_telecom_data()

    print("\n--- First 5 Rows ---")
    print(df.head())

    print("\n--- Dataset Shape ---")
    print(df.shape)

    print("\n--- Column Names ---")
    print(df.columns.tolist())

    print("\n--- Missing Values ---")
    print(df.isnull().sum())

    print("\n--- Duplicate Records ---")
    print(df.duplicated().sum())

    print("\n--- Churn Distribution ---")
    print(df["Churn"].value_counts())

