
import joblib
import pandas as pd

from pathlib import Path
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report
)

from src.data.preprocessing import preprocess_data


def evaluate_models():

    print("\n========== MODEL EVALUATION ==========")

    # Load test data
    X_train, X_test, y_train, y_test, preprocessor = preprocess_data()

    model_dir = Path("models/telecom")

    model_files = {
        "Logistic Regression": "logistic_regression.pkl",
        "Random Forest": "random_forest.pkl",
        "Decision Tree": "decision_tree.pkl"
    }

    results = []

    for model_name, filename in model_files.items():

        model_path = model_dir / filename

        if not model_path.exists():
            print(f"\nModel not found: {model_path}")
            print("Run model training first.")
            continue

        model = joblib.load(model_path)

        predictions = model.predict(X_test)
        probabilities = model.predict_proba(X_test)[:, 1]

        accuracy = accuracy_score(y_test, predictions)
        precision = precision_score(
            y_test, predictions, zero_division=0
        )
        recall = recall_score(
            y_test, predictions, zero_division=0
        )
        f1 = f1_score(
            y_test, predictions, zero_division=0
        )
        roc_auc = roc_auc_score(y_test, probabilities)

        results.append({
            "Model": model_name,
            "Accuracy": accuracy,
            "Precision": precision,
            "Recall": recall,
            "F1 Score": f1,
            "ROC AUC": roc_auc
        })

        print(f"\n========== {model_name} ==========")
        print(f"Accuracy:  {accuracy:.4f}")
        print(f"Precision: {precision:.4f}")
        print(f"Recall:    {recall:.4f}")
        print(f"F1 Score:  {f1:.4f}")
        print(f"ROC AUC:   {roc_auc:.4f}")

        print("\nConfusion Matrix:")
        print(confusion_matrix(y_test, predictions))

        print("\nClassification Report:")
        print(classification_report(
            y_test,
            predictions,
            zero_division=0
        ))

    if results:

        results_df = pd.DataFrame(results)

        print("\n========== MODEL COMPARISON ==========")
        print(results_df.to_string(index=False))

        output_dir = Path("outputs/reports")
        output_dir.mkdir(parents=True, exist_ok=True)

        results_df.to_csv(
            output_dir / "model_evaluation.csv",
            index=False
        )

        best_model = results_df.loc[
            results_df["F1 Score"].idxmax()
        ]

        print("\nBest Model:", best_model["Model"])
        print(f"Best F1 Score: {best_model['F1 Score']:.4f}")

        print("\nEvaluation report saved successfully!")


if __name__ == "__main__":
    evaluate_models()
