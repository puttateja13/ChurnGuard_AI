from src.models.predict import predict_churn


def simulate_changes(customer_data, changes):

    print("\n========== WHAT-IF SIMULATION ==========")

    # Original customer data
    original_customer = customer_data.copy()

    # Modified customer data
    modified_customer = customer_data.copy()
    modified_customer.update(changes)

    # Predict original churn probability
    original_result = predict_churn(original_customer)

    # Predict modified churn probability
    modified_result = predict_churn(modified_customer)

    original_probability = original_result["probability"]

    modified_probability = modified_result["probability"]

    # Calculate change in percentage points
    difference = (
        modified_probability - original_probability
    ) * 100

    risk_reduction = (
        original_probability - modified_probability
    ) * 100

    print("\n========== SIMULATION RESULTS ==========")

    print("Selected Model:", original_result["model"])

    print("\nProposed Customer Changes:")

    for feature, value in changes.items():
        print(
            f"{feature}: "
            f"{original_customer.get(feature)} -> {value}"
        )

    print(
        f"\nOriginal Churn Probability: "
        f"{original_probability * 100:.2f}%"
    )

    print(
        f"Modified Churn Probability: "
        f"{modified_probability * 100:.2f}%"
    )

    print(
        f"Change in Churn Probability: "
        f"{difference:+.2f} percentage points"
    )

    if difference < 0:
        status = "Predicted churn risk decreased."

    elif difference > 0:
        status = "Predicted churn risk increased."

    else:
        status = "No change in predicted churn risk."

    print("\nResult:", status)

    print("\nWhat-if Simulation Completed Successfully!")

    return {
        "Model": original_result["model"],

        "Original Probability": round(
            original_probability * 100, 2
        ),

        "Modified Probability": round(
            modified_probability * 100, 2
        ),

        "Risk Reduction": round(
            risk_reduction, 2
        ),

        "Status": status,

        "original_probability": float(
            original_probability
        ),

        "modified_probability": float(
            modified_probability
        ),

        "difference_percentage_points": float(
            difference
        )
    }


# Maintain compatibility with existing project files
def run_what_if_analysis(customer_data, changes):

    return simulate_changes(customer_data, changes)


if __name__ == "__main__":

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

    # Proposed retention strategy
    proposed_changes = {
        "Contract": "One year",
        "MonthlyCharges": 65.0,
        "TechSupport": "Yes"
    }

    result = simulate_changes(
        sample_customer,
        proposed_changes
    )