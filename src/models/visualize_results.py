import joblib
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path
from sklearn.metrics import (
    confusion_matrix,
    roc_curve,
    roc_auc_score,
    precision_recall_curve,
    average_precision_score
)

from src.data.preprocessing import preprocess_data


def visualize_results():

    print("\n========== MODEL VISUALIZATION ==========")

    X_train, X_test, y_train, y_test, _ = preprocess_data()

    model_dir = Path("models/telecom")
    output_dir = Path("outputs/reports")

    output_dir.mkdir(parents=True, exist_ok=True)

    models = {
        "Logistic Regression": "logistic_regression.pkl",
        "Random Forest": "random_forest.pkl",
        "Decision Tree": "decision_tree.pkl"
    }

    sns.set_theme(style="whitegrid")

    roc_results = {}
    pr_results = {}

    # 1. Confusion matrices
    for name, filename in models.items():

        model = joblib.load(model_dir / filename)

        predictions = model.predict(X_test)
        probabilities = model.predict_proba(X_test)[:, 1]

        cm = confusion_matrix(y_test, predictions)

        plt.figure(figsize=(6, 5))

        sns.heatmap(
            cm,
            annot=True,
            fmt="d",
            cmap="Blues",
            xticklabels=["No Churn", "Churn"],
            yticklabels=["No Churn", "Churn"]
        )

        plt.title(f"{name} - Confusion Matrix")
        plt.xlabel("Predicted Label")
        plt.ylabel("Actual Label")
        plt.tight_layout()

        filename = name.lower().replace(" ", "_")

        plt.savefig(
            output_dir / f"{filename}_confusion_matrix.png",
            dpi=300
        )

        plt.close()

        # Store ROC curve data
        fpr, tpr, _ = roc_curve(y_test, probabilities)
        auc = roc_auc_score(y_test, probabilities)

        roc_results[name] = (fpr, tpr, auc)

        # Store precision-recall data
        precision, recall, _ = precision_recall_curve(
            y_test, probabilities
        )

        ap = average_precision_score(
            y_test, probabilities
        )

        pr_results[name] = (precision, recall, ap)

    # 2. ROC curve comparison
    plt.figure(figsize=(8, 6))

    for name, (fpr, tpr, auc) in roc_results.items():

        plt.plot(
            fpr,
            tpr,
            linewidth=2,
            label=f"{name} (AUC = {auc:.3f})"
        )

    plt.plot([0, 1], [0, 1], "k--")

    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.title("ROC Curve - Model Comparison")
    plt.legend()
    plt.tight_layout()

    plt.savefig(output_dir / "roc_curve.png", dpi=300)
    plt.close()

    # 3. Precision-recall curve
    plt.figure(figsize=(8, 6))

    for name, (precision, recall, ap) in pr_results.items():

        plt.plot(
            recall,
            precision,
            linewidth=2,
            label=f"{name} (AP = {ap:.3f})"
        )

    plt.axhline(
        y=y_test.mean(),
        linestyle="--",
        color="gray",
        label="Baseline"
    )

    plt.xlabel("Recall")
    plt.ylabel("Precision")
    plt.title("Precision-Recall Curve")
    plt.legend()
    plt.tight_layout()

    plt.savefig(
        output_dir / "precision_recall_curve.png",
        dpi=300
    )

    plt.close()

    # 4. Model performance comparison
    results = pd.read_csv(
        output_dir / "model_evaluation.csv"
    )

    results.set_index("Model").plot(
        kind="bar",
        figsize=(12, 6),
        colormap="viridis"
    )

    plt.title("ChurnGuard AI - Model Performance")
    plt.ylabel("Score")
    plt.xlabel("Machine Learning Models")
    plt.ylim(0, 1)
    plt.xticks(rotation=0)
    plt.legend(loc="lower right")
    plt.tight_layout()

    plt.savefig(
        output_dir / "model_comparison.png",
        dpi=300
    )

    plt.close()

    print("\nAll visualizations saved successfully!")
    print(f"Output directory: {output_dir}")


if __name__ == "__main__":
    visualize_results()