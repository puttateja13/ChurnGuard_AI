
import pandas as pd

from src.data.load_data import load_telecom_data


def engineer_features(df):
    """
    Create additional features for the telecom customer churn dataset.
    """

    df = df.copy()

    # Convert TotalCharges from text to numeric.
    # Blank or invalid values will become NaN.
    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"].astype(str).str.strip(),
        errors="coerce"
    )

    # 1. Customer tenure groups
    df["TenureGroup"] = df["tenure"].apply(
        lambda x:
        "New" if x <= 12
        else "Medium" if x <= 36
        else "Long-term"
    )

    # 2. Monthly charge category
    df["ChargeCategory"] = df["MonthlyCharges"].apply(
        lambda x:
        "Low" if x < 35
        else "Medium" if x < 70
        else "High"
    )

    # 3. Total services used
    service_columns = [
        "PhoneService",
        "MultipleLines",
        "OnlineSecurity",
        "OnlineBackup",
        "DeviceProtection",
        "TechSupport",
        "StreamingTV",
        "StreamingMovies"
    ]

    df["TotalServices"] = (
        df[service_columns]
        .apply(lambda col: col.eq("Yes").astype(int))
        .sum(axis=1)
    )

    # 4. Average monthly spending relative to tenure
    df["AverageMonthlySpend"] = (
        df["TotalCharges"] /
        df["tenure"].replace(0, 1)
    )

    # 5. Contract risk category
    df["ContractRisk"] = df["Contract"].map({
        "Month-to-month": "High",
        "One year": "Medium",
        "Two year": "Low"
    })

    # Display results
    print("\n========== FEATURE ENGINEERING ==========")

    print("\nNew Features:")
    print([
        "TenureGroup",
        "ChargeCategory",
        "TotalServices",
        "AverageMonthlySpend",
        "ContractRisk"
    ])

    print("\nTenure Group Distribution:")
    print(df["TenureGroup"].value_counts())

    print("\nCharge Category Distribution:")
    print(df["ChargeCategory"].value_counts())

    print("\nContract Risk Distribution:")
    print(df["ContractRisk"].value_counts())

    print("\nMissing Values in New Features:")
    new_features = [
        "TenureGroup",
        "ChargeCategory",
        "TotalServices",
        "AverageMonthlySpend",
        "ContractRisk"
    ]
    print(df[new_features].isnull().sum())

    print("\nFinal Dataset Shape:", df.shape)

    print("\nFeature Engineering Completed Successfully!")

    return df


if __name__ == "__main__":

    # Load original telecom dataset
    df = load_telecom_data()

    # Apply feature engineering
    engineered_df = engineer_features(df)

    print("\nFirst 5 Rows of Engineered Dataset:")
    print(engineered_df.head())
