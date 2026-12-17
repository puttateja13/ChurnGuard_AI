import joblib
import pandas as pd

from pathlib import Path
from functools import lru_cache

from src.features.feature_engineering import engineer_features


MODEL_DIR = Path("models/telecom")


# Load trained models and preprocessing pipeline
@lru_cache(maxsize=1)
def load_artifacts():

    preprocessor = joblib.load(
        MODEL_DIR / "preprocessor.pkl"
    )

    models = {
        "Logistic Regression": joblib.load(
            MODEL_DIR / "logistic_regression.pkl"
        ),

        "Random Forest": joblib.load(
            MODEL_DIR / "random_forest.pkl"
        ),

        "Decision Tree": joblib.load(
            MODEL_DIR / "decision_tree.pkl"
        )
    }

    return preprocessor, models


def predict_churn(customer_data):

    # Load saved artifacts
    preprocessor, models = load_artifacts()

    # Convert customer input into DataFrame
    customer_df = pd.DataFrame([customer_data])

    # Remove unnecessary columns
    customer_df = customer_df.drop(
        columns=["customerID", "Churn"],
        errors="ignore"
    )

    # Convert TotalCharges into numeric format
    customer_df["TotalCharges"] = pd.to_numeric(
        customer_df["TotalCharges"].astype(str).str.strip(),
        errors="coerce"
    )

    # Apply feature engineering
    customer_df = engineer_features(customer_df)

    # Apply saved preprocessing pipeline
    processed_data = preprocessor.transform(customer_df)

    print("\n========== CHURN PREDICTIONS ==========")

    results = {}

    # Generate predictions from all trained models
    for name, model in models.items():

        prediction = int(
            model.predict(processed_data)[0]
        )

        probability = float(
            model.predict_proba(processed_data)[0, 1]
        )

        churn_status = (
            "Likely to Churn"
            if prediction == 1
            else "Not Likely to Churn"
        )

        results[name] = {
            "prediction": prediction,
            "churn_status": churn_status,
            "probability": probability,
            "churn_probability": round(
                probability * 100, 2
            )
        }

        print(f"\nModel: {name}")
        print("Prediction:", churn_status)
        print(f"Churn Probability: {probability * 100:.2f}%")

    # Select primary prediction model
    primary_model = "Logistic Regression"

    primary_result = results[primary_model]

    print("\n========== FINAL PREDICTION ==========")

    print("Selected Model:", primary_model)

    print(
        "Churn Status:",
        primary_result["churn_status"]
    )

    print(
        f"Churn Probability: "
        f"{primary_result['churn_probability']:.2f}%"
    )

    print("\nPrediction Completed Successfully!")

    # Return results for dashboard and simulation
    return {
        "model": primary_model,
        "prediction": primary_result["prediction"],
        "probability": primary_result["probability"],
        "churn_status": primary_result["churn_status"],
        "churn_probability": primary_result["churn_probability"],
        "all_models": results
    }


if __name__ == "__main__":

    # Example telecom customer
    sample_customer = {
        "gender": "Male",
        "SeniorCitizen": 0,
        "Partner": "No",
        "Dependents": "No",
        "tenure": 5,
        "PhoneService": "Yes",
        "MultipleLines": "No",
        "InternetService": "Fiber optic",
        "OnlineSecurity": "No",
        "OnlineBackup": "No",
        "DeviceProtection": "No",
        "TechSupport": "No",
        "StreamingTV": "Yes",
        "StreamingMovies": "Yes",
        "Contract": "Month-to-month",
        "PaperlessBilling": "Yes",
        "PaymentMethod": "Electronic check",
        "MonthlyCharges": 85.0,
        "TotalCharges": 425.0
    }

    predictions = predict_churn(sample_customer)