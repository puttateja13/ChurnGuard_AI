
import joblib
import pandas as pd

from pathlib import Path


def analyze_feature_importance():

    print("\n========== FEATURE IMPORTANCE ANALYSIS ==========")

    model_path = Path("models/telecom/random_forest.pkl")
    preprocessor_path = Path("models/telecom/preprocessor.pkl")

    model = joblib.load(model_path)
    preprocessor = joblib.load(preprocessor_path)

    # Get transformed feature names
    feature_names = preprocessor.get_feature_names_out()

    # Get Random Forest feature importance
    importance = model.feature_importances_

    # Create DataFrame
    importance_df = pd.DataFrame({
        "Feature": feature_names,
        "Importance": importance
    })

    # Sort by importance
    importance_df = importance_df.sort_values(
        by="Importance",
        ascending=False
    )

    print("\nTop 15 Important Features:")
    print(importance_df.head(15).to_string(index=False))

    # Save results
    output_dir = Path("outputs/reports")
    output_dir.mkdir(parents=True, exist_ok=True)

    importance_df.to_csv(
        output_dir / "feature_importance.csv",
        index=False
    )

    print("\nFeature importance saved successfully!")


if __name__ == "__main__":
    analyze_feature_importance()
