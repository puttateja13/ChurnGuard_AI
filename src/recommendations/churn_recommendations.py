def generate_recommendations(customer, churn_probability):

    recommendations = []

    # Determine customer risk level
    if churn_probability >= 0.75:
        risk_level = "Critical"
        priority = "Immediate"

    elif churn_probability >= 0.50:
        risk_level = "High"
        priority = "High"

    elif churn_probability >= 0.30:
        risk_level = "Medium"
        priority = "Moderate"

    else:
        risk_level = "Low"
        priority = "Routine"

    # Contract-based recommendations
    if customer.get("Contract") == "Month-to-month":
        recommendations.append(
            "Offer a discounted annual contract."
        )

    # Monthly charges
    if customer.get("MonthlyCharges", 0) >= 70:
        recommendations.append(
            "Offer a personalized discount or affordable plan."
        )

    # New customers
    if customer.get("tenure", 0) <= 12:
        recommendations.append(
            "Provide onboarding support and loyalty benefits."
        )

    # Technical support
    if customer.get("TechSupport") == "No":
        recommendations.append(
            "Offer complimentary technical support."
        )

    # Online security
    if customer.get("OnlineSecurity") == "No":
        recommendations.append(
            "Offer a free online security trial."
        )

    # Internet service
    if customer.get("InternetService") == "Fiber optic":
        recommendations.append(
            "Review internet service quality and customer satisfaction."
        )

    # Payment method
    if customer.get("PaymentMethod") == "Electronic check":
        recommendations.append(
            "Offer incentives for automatic payment enrollment."
        )

    # Long-term customers
    if customer.get("tenure", 0) >= 36:
        recommendations.append(
            "Provide exclusive long-term customer loyalty rewards."
        )

    # High-risk customers
    if churn_probability >= 0.75:
        recommendations.insert(
            0,
            "Arrange immediate contact from the retention team."
        )

    # Low-risk customers
    if churn_probability < 0.30:
        recommendations = [
            "Maintain service quality and regular engagement.",
            "Provide periodic loyalty rewards."
        ]

    # Default recommendation
    if not recommendations:
        recommendations.append(
            "Conduct a customer satisfaction survey."
        )

    return {
        "Churn Probability": round(churn_probability * 100, 2),
        "Risk Level": risk_level,
        "Priority": priority,
        "Recommendations": recommendations
    }


if __name__ == "__main__":

    sample_customer = {
        "Contract": "Month-to-month",
        "MonthlyCharges": 95.50,
        "tenure": 6,
        "TechSupport": "No",
        "OnlineSecurity": "No",
        "InternetService": "Fiber optic",
        "PaymentMethod": "Electronic check"
    }

    churn_probability = 0.82

    result = generate_recommendations(
        sample_customer,
        churn_probability
    )

    print("\n========== RETENTION RECOMMENDATIONS ==========")

    print(f"\nChurn Probability: {result['Churn Probability']}%")
    print(f"Risk Level: {result['Risk Level']}")
    print(f"Priority: {result['Priority']}")

    print("\nRecommended Actions:")

    for i, recommendation in enumerate(
        result["Recommendations"], 1
    ):
        print(f"{i}. {recommendation}")

    print("\nRecommendation Engine Completed Successfully!")