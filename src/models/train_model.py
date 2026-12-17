
import joblib
from pathlib import Path

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report

from src.data.preprocessing import preprocess_data


def train_models():
    print("\n========== MODEL TRAINING ==========")

    # Load preprocessed training and testing data
    X_train, X_test, y_train, y_test, preprocessor = preprocess_data()

    # Define models
    models = {
        "Logistic Regression": LogisticRegression(
            max_iter=1000,
            random_state=42
        ),

        "Random Forest": RandomForestClassifier(
            n_estimators=200,
            random_state=42,
            class_weight="balanced"
        ),

        "Decision Tree": DecisionTreeClassifier(
            max_depth=8,
            random_state=42,
            class_weight="balanced"
        )
    }

    # Create model output directory
    output_dir = Path("models/telecom")
    output_dir.mkdir(parents=True, exist_ok=True)

    results = {}

    for name, model in models.items():
        print(f"\nTraining {name}...")

        # Train model
        model.fit(X_train, y_train)

        # Predictions
        predictions = model.predict(X_test)

        # Evaluate accuracy
        accuracy = accuracy_score(y_test, predictions)
        results[name] = accuracy

        print(f"{name} Accuracy: {accuracy:.4f}")

        print("\nClassification Report:")
        print(classification_report(y_test, predictions))

        # Save trained model
        filename = name.lower().replace(" ", "_") + ".pkl"
        model_path = output_dir / filename

        joblib.dump(model, model_path)

        print(f"Model saved: {model_path}")

    # Save preprocessing pipeline
    joblib.dump(
        preprocessor,
        output_dir / "preprocessor.pkl"
    )

    print("\n========== MODEL COMPARISON ==========")

    for name, accuracy in results.items():
        print(f"{name}: {accuracy:.4f}")

    best_model = max(results, key=results.get)

    print(f"\nBest Model: {best_model}")
    print(f"Best Accuracy: {results[best_model]:.4f}")

    print("\nModel Training Completed Successfully!")

    return results


if __name__ == "__main__":
    train_models()
