import joblib
import shap
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

from src.data.preprocessing import preprocess_data


def explain_model():

    print("\n========== EXPLAINABLE AI (SHAP) ==========")

    # Load preprocessed data
    X_train, X_test, y_train, y_test, _ = preprocess_data()

    model_dir = Path("models/telecom")
    output_dir = Path("outputs/reports")

    output_dir.mkdir(parents=True, exist_ok=True)

    # Load trained Logistic Regression model
    model = joblib.load(
        model_dir / "logistic_regression.pkl"
    )

    preprocessor = joblib.load(
        model_dir / "preprocessor.pkl"
    )

    # Extract feature names
    feature_names = preprocessor.get_feature_names_out()

    # Convert sparse matrices if required
    if hasattr(X_train, "toarray"):
        X_train = X_train.toarray()

    if hasattr(X_test, "toarray"):
        X_test = X_test.toarray()

    X_train_df = pd.DataFrame(
        X_train,
        columns=feature_names
    )

    X_test_df = pd.DataFrame(
        X_test,
        columns=feature_names
    )

    # Select samples for efficient SHAP computation
    background = X_train_df.sample(
        n=100,
        random_state=42
    )

    sample_data = X_test_df.sample(
        n=200,
        random_state=42
    )

    print("\nCreating SHAP explainer...")

    explainer = shap.LinearExplainer(
        model,
        background
    )

    shap_values = explainer(sample_data)

    # 1. SHAP summary plot
    shap.plots.beeswarm(
        shap_values,
        max_display=15,
        show=False
    )

    plt.tight_layout()

    plt.savefig(
        output_dir / "shap_summary.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    # 2. Global feature importance
    shap.plots.bar(
        shap_values,
        max_display=15,
        show=False
    )

    plt.tight_layout()

    plt.savefig(
        output_dir / "shap_feature_importance.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    # 3. Individual customer explanation
    shap.plots.waterfall(
        shap_values[0],
        max_display=15,
        show=False
    )

    plt.tight_layout()

    plt.savefig(
        output_dir / "shap_customer_explanation.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    # 4. Save feature importance report
    importance = pd.DataFrame({
        "Feature": feature_names,
        "Importance": abs(shap_values.values).mean(axis=0)
    })

    importance = importance.sort_values(
        by="Importance",
        ascending=False
    )

    importance.to_csv(
        output_dir / "shap_feature_importance.csv",
        index=False
    )

    print("\nTop 10 Churn Influencing Features:")
    print(importance.head(10).to_string(index=False))

    print("\nSHAP reports saved successfully!")
    print("\nExplainable AI Completed Successfully!")


if __name__ == "__main__":
    explain_model()