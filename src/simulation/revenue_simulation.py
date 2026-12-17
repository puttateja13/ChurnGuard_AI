def calculate_revenue_risk(
    monthly_charges,
    churn_probability,
    months=12,
    retention_success_rate=0.30
):

    annual_revenue = monthly_charges * months

    expected_revenue_loss = (
        annual_revenue * churn_probability
    )

    potential_savings = (
        expected_revenue_loss * retention_success_rate
    )

    return {
        "Annual Revenue": round(annual_revenue, 2),

        "Expected Revenue Loss": round(
            expected_revenue_loss, 2
        ),

        "Potential Revenue Savings": round(
            potential_savings, 2
        )
    }


if __name__ == "__main__":

    result = calculate_revenue_risk(
        monthly_charges=95.50,
        churn_probability=0.82
    )

    print("\n========== REVENUE SIMULATION ==========")

    for key, value in result.items():
        print(f"{key}: ${value:,.2f}")

    print("\nRevenue Simulation Completed Successfully!")