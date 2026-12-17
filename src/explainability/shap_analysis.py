
import joblib
import pandas as pd
import shap

from pathlib import Path
import matplotlib.pyplot as plt

from src.data.preprocessing import preprocess_data


def run_shap_analysis():

    print("\n========== SHAP EXPLAINABILITY ==========")

    # Load test data
    X_train, X_test, y_train, y_test, preprocessor = preprocess_data()

    # Load Random Forest model
    model = joblib.load(
        "models/telecom/random_forest.pkl"
    )

    # Limit sample size for faster SHAP calculation
    sample_size = min(200, X_test.shape[0])

    X_sample = X_test[:sample_size]

    # Create SHAP explainer
    explainer = shap.TreeExplainer(model)

    # Calculate SHAP values
    shap_values = explainer.shap_values(X_sample)

    # Handle binary classification output
    if isinstance(shap_values, list):
        values = shap_values[1]
    elif len(shap_values.shape) == 3:
        values = shap_values[:, :, 1]
    else:
        values = shap_values

    # Get feature names
    feature_names = preprocessor.get_feature_names_out()

    # Create SHAP summary plot
    output_dir = Path("outputs/reports")
    output_dir.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(12, 8))

    shap.summary_plot(
        values,
        X_sample,
        feature_names=feature_names,
        show=False
    )

    plt.tight_layout()

    plt.savefig(
        output_dir / "shap_summary.png",
        bbox_inches="tight"
    )

    plt.close()

    print("\nSHAP Summary Plot saved successfully!")
    print("Location: outputs/reports/shap_summary.png")

    print("\nSHAP Analysis Completed Successfully!")


if __name__ == "__main__":
    run_shap_analysis()
