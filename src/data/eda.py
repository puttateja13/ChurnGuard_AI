
from src.data.load_data import load_telecom_data

# Load dataset
df = load_telecom_data()

print("\n========== DATASET INFORMATION ==========")

# Dataset dimensions
print("\nDataset Shape:")
print(df.shape)

# Data types
print("\nColumn Data Types:")
print(df.dtypes)

# Statistical summary
print("\nNumerical Summary:")
print(df.describe())

# Categorical summary
print("\nCategorical Summary:")
print(df.describe(include="str"))

# Churn percentage
print("\nChurn Percentage:")
print(df["Churn"].value_counts(normalize=True) * 100)

# Customer tenure analysis
print("\nAverage Tenure:")
print(df.groupby("Churn")["tenure"].mean())

# Monthly charges analysis
print("\nAverage Monthly Charges:")
print(df.groupby("Churn")["MonthlyCharges"].mean())

print("\n========== EDA COMPLETED ==========")
