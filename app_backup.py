
import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import plotly.graph_objects as go

from pathlib import Path
from src.recommendations.churn_recommendations import generate_recommendations


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="ChurnGuard AI | Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');

:root {
    --ink: #17233b;
    --muted: #718096;
    --blue: #3867f4;
    --blue-dark: #244ed8;
    --line: #e6ebf3;
    --surface: #ffffff;
    --canvas: #f4f7fc;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 85% 0%, rgba(91, 125, 255, .08), transparent 28rem),
        var(--canvas);
    color: var(--ink);
}

[data-testid="stHeader"] {
    background: rgba(244, 247, 252, .82);
}

[data-testid="stSidebar"] {
    background: linear-gradient(165deg, #101a31 0%, #17264b 58%, #1b3262 100%);
    border-right: 1px solid rgba(255,255,255,.07);
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.1rem;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #dbe6ff;
}

[data-testid="stSidebar"] hr {
    border-color: rgba(203, 213, 225, .20);
    margin: 1.25rem 0;
}

[data-testid="stSidebar"] .stRadio > label {
    color: #9eb7e9;
    font-size: .72rem;
    font-weight: 800;
    letter-spacing: .12em;
    text-transform: uppercase;
    margin-bottom: .6rem;
}

[data-testid="stSidebar"] .stRadio [role="radiogroup"] {
    gap: .28rem;
}

[data-testid="stSidebar"] .stRadio [role="radiogroup"] label {
    padding: .55rem .7rem;
    border-radius: 10px;
    transition: background .18s ease, transform .18s ease;
}

[data-testid="stSidebar"] .stRadio [role="radiogroup"] label:hover {
    background: rgba(255,255,255,.09);
    transform: translateX(2px);
}

[data-testid="stSidebar"] .stRadio [role="radiogroup"] label p {
    color: #e4ecff;
    font-weight: 600;
    font-size: .9rem;
}

.main .block-container {
    max-width: 1500px;
    padding-top: 2.2rem;
    padding-bottom: 2.5rem;
}

.main-title {
    font-family: 'Manrope', sans-serif;
    font-size: clamp(1.8rem, 3vw, 2.35rem);
    line-height: 1.15;
    font-weight: 800;
    letter-spacing: -.045em;
    color: #15213a;
    margin: 0 0 .45rem 0;
}

.subtitle {
    color: var(--muted);
    font-size: .96rem;
    line-height: 1.6;
    margin-bottom: 1.8rem;
}

.section-title {
    color: #1a2944;
    font-family: 'Manrope', sans-serif;
    font-size: 1.25rem;
    font-weight: 800;
    letter-spacing: -.025em;
    margin: 1.35rem 0 .9rem 0;
}

.metric-card {
    position: relative;
    overflow: hidden;
    background: linear-gradient(145deg, #ffffff 0%, #fbfcff 100%);
    padding: 1.25rem 1.35rem;
    border-radius: 18px;
    border: 1px solid rgba(224, 231, 242, .95);
    box-shadow: 0 8px 24px rgba(25, 45, 85, .055);
    min-height: 132px;
    transition: transform .2s ease, box-shadow .2s ease;
}

.metric-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 14px 30px rgba(25, 45, 85, .10);
}

.metric-card:before {
    content: "";
    position: absolute;
    left: 0;
    top: 0;
    bottom: 0;
    width: 4px;
    background: linear-gradient(180deg, #6689ff, #385ee8);
}

.metric-label {
    color: #718096;
    font-size: .78rem;
    font-weight: 700;
    letter-spacing: .015em;
}

.metric-value {
    color: #17233b;
    font-family: 'Manrope', sans-serif;
    font-size: 1.9rem;
    font-weight: 800;
    letter-spacing: -.04em;
    margin-top: .65rem;
}

.metric-note {
    color: #8491a5;
    font-size: .75rem;
    margin-top: .25rem;
}

.info-card, .result-card {
    background: rgba(255,255,255,.94);
    padding: 1.25rem 1.4rem;
    border: 1px solid var(--line);
    border-radius: 16px;
    box-shadow: 0 7px 22px rgba(25, 45, 85, .045);
    margin-bottom: 1rem;
}

.small-label {
    color: #7a879b;
    font-size: .72rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: .09em;
}

.big-number {
    color: #17233b;
    font-family: 'Manrope', sans-serif;
    font-size: 2.25rem;
    font-weight: 800;
}

div.stButton > button,
div.stFormSubmitButton > button,
[data-testid="stDownloadButton"] button {
    background: linear-gradient(105deg, #3867f4 0%, #5a58e8 100%);
    color: #fff;
    border: 0;
    border-radius: 11px;
    min-height: 2.7rem;
    padding: .55rem 1.15rem;
    font-weight: 700;
    box-shadow: 0 7px 16px rgba(56, 103, 244, .19);
    transition: transform .18s ease, box-shadow .18s ease;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover,
[data-testid="stDownloadButton"] button:hover {
    color: #fff;
    border: 0;
    transform: translateY(-1px);
    box-shadow: 0 10px 22px rgba(56, 103, 244, .26);
}

[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input,
[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    border-radius: 10px;
}

[data-testid="stForm"] {
    background: rgba(255,255,255,.72);
    border: 1px solid var(--line);
    border-radius: 18px;
    padding: 1.2rem 1.25rem .8rem;
    box-shadow: 0 8px 24px rgba(25, 45, 85, .04);
}

[data-testid="stDataFrame"],
[data-testid="stTable"] {
    border: 1px solid var(--line);
    border-radius: 13px;
    overflow: hidden;
}

[data-testid="stAlert"] {
    border-radius: 12px;
}

.stCaption {
    color: #8793a6;
}

hr {
    border-color: var(--line);
}

footer {
    visibility: hidden;
}

@media (max-width: 900px) {
    .main .block-container {
        padding: 1.3rem 1rem 2rem;
    }
    .metric-card {
        min-height: 112px;
        padding: 1rem;
    }
    .metric-value {
        font-size: 1.55rem;
    }
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# PROJECT PATHS
# =========================================================

DATA_PATH = Path(
    "data/raw/telecom/WA_Fn-UseC_-Telco-Customer-Churn.csv"
)

MODEL_DIR = Path("models/telecom")
REPORT_DIR = Path("outputs/reports")


# =========================================================
# LOAD DATA AND MODELS
# =========================================================

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


@st.cache_resource
def load_models():

    model_files = {
        "Logistic Regression": "logistic_regression.pkl",
        "Random Forest": "random_forest.pkl",
        "Decision Tree": "decision_tree.pkl"
    }

    loaded_models = {}

    for name, filename in model_files.items():
        loaded_models[name] = joblib.load(
            MODEL_DIR / filename
        )

    loaded_preprocessor = joblib.load(
        MODEL_DIR / "preprocessor.pkl"
    )

    return loaded_models, loaded_preprocessor


try:
    df = load_data()
    models, preprocessor = load_models()

except Exception as error:
    st.error(f"Could not load the project files: {error}")
    st.info(
        "Check that the dataset and trained models exist in their expected folders."
    )
    st.stop()


# =========================================================
# HELPER FUNCTIONS
# =========================================================

def metric_card(label, value, note):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def page_header(title, description):
    st.markdown(
        f'<div class="main-title">{title}</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        f'<div class="subtitle">{description}</div>',
        unsafe_allow_html=True
    )


def make_customer_dataframe(customer):
    return pd.DataFrame([customer])


def predict_customer(customer, model_name):

    customer_df = make_customer_dataframe(customer)

    customer_df["TotalCharges"] = pd.to_numeric(
        customer_df["TotalCharges"],
        errors="coerce"
    )

    transformed = preprocessor.transform(customer_df)

    model = models[model_name]

    prediction = model.predict(transformed)[0]
    probability = model.predict_proba(transformed)[0][1]

    return int(prediction), float(probability)


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown(
        """
        <div style="padding: 15px 0 25px 0;">
            <div style="font-size: 30px;">🛡️</div>
            <div style="font-size: 23px; font-weight: 800;">
                ChurnGuard AI
            </div>
            <div style="font-size: 11px; color: #93c5fd;">
                CUSTOMER INTELLIGENCE PLATFORM
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    page = st.radio(
        "MAIN MENU",
        [
            "Dashboard Overview",
            "Churn Prediction",
            "Retention Strategy",
            "Feature Intelligence",
            "Model Performance",
            "Dataset Explorer"
        ],
        label_visibility="visible"
    )

    st.markdown("---")

    st.markdown(
        """
        <div style="font-size: 12px; color: #93c5fd;">
            AI PLATFORM STATUS
        </div>
        <div style="font-size: 14px; font-weight: 600; margin-top: 7px;">
            🟢 Models Loaded
        </div>
        <div style="font-size: 11px; color: #9ca3af; margin-top: 20px;">
            ChurnGuard AI<br>
            Telecom Analytics Edition
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# DASHBOARD OVERVIEW
# =========================================================

if page == "Dashboard Overview":

    page_header(
        "Dashboard Overview",
        "Monitor customer retention, churn patterns and business performance."
    )

    total_customers = len(df)
    churned = int((df["Churn"] == "Yes").sum())
    retained = int((df["Churn"] == "No").sum())
    churn_rate = churned / total_customers * 100

    avg_monthly = df["MonthlyCharges"].mean()

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card(
            "Total Customers",
            f"{total_customers:,}",
            "Customers in dataset"
        )

    with c2:
        metric_card(
            "Churned Customers",
            f"{churned:,}",
            "Customers who left"
        )

    with c3:
        metric_card(
            "Retention Rate",
            f"{retained / total_customers * 100:.1f}%",
            "Customers retained"
        )

    with c4:
        metric_card(
            "Churn Rate",
            f"{churn_rate:.1f}%",
            "Historical churn percentage"
        )

    st.markdown('<div class="section-title">Customer Analytics</div>',
                unsafe_allow_html=True)

    left, right = st.columns(2)

    with left:

        churn_counts = df["Churn"].value_counts().reset_index()
        churn_counts.columns = ["Status", "Customers"]

        fig = px.pie(
            churn_counts,
            names="Status",
            values="Customers",
            hole=0.65,
            title="Customer Churn Distribution",
            color="Status",
            color_discrete_map={
                "Yes": "#ef4444",
                "No": "#2563eb"
            }
        )

        fig.update_layout(
            paper_bgcolor="white",
            plot_bgcolor="white",
            legend_title_text="Customer Status",
            margin=dict(t=55, b=15, l=15, r=15)
        )

        st.plotly_chart(fig, width="stretch")

    with right:

        contract_data = pd.crosstab(
            df["Contract"],
            df["Churn"]
        ).reset_index()

        fig = px.bar(
            contract_data,
            x="Contract",
            y=["No", "Yes"],
            barmode="group",
            title="Churn by Contract Type",
            color_discrete_map={
                "No": "#2563eb",
                "Yes": "#ef4444"
            }
        )

        fig.update_layout(
            paper_bgcolor="white",
            plot_bgcolor="white",
            margin=dict(t=55, b=15, l=15, r=15)
        )

        st.plotly_chart(fig, width="stretch")

    left, right = st.columns(2)

    with left:

        fig = px.histogram(
            df,
            x="tenure",
            color="Churn",
            nbins=25,
            barmode="overlay",
            title="Customer Tenure Distribution",
            color_discrete_map={
                "No": "#2563eb",
                "Yes": "#ef4444"
            }
        )

        fig.update_layout(
            paper_bgcolor="white",
            plot_bgcolor="white"
        )

        st.plotly_chart(fig, width="stretch")

    with right:

        fig = px.box(
            df,
            x="Churn",
            y="MonthlyCharges",
            color="Churn",
            title="Monthly Charges by Churn Status",
            color_discrete_map={
                "No": "#2563eb",
                "Yes": "#ef4444"
            }
        )

        fig.update_layout(
            paper_bgcolor="white",
            plot_bgcolor="white"
        )

        st.plotly_chart(fig, width="stretch")


# =========================================================
# CHURN PREDICTION
# =========================================================

elif page == "Churn Prediction":

    page_header(
        "Customer Churn Prediction",
        "Enter customer information to estimate churn probability using machine learning."
    )

    st.markdown(
        '<div class="section-title">Customer Information</div>',
        unsafe_allow_html=True
    )

    with st.form("prediction_form"):

        col1, col2, col3 = st.columns(3)

        with col1:

            st.markdown("**Personal Information**")

            gender = st.selectbox(
                "Gender", ["Male", "Female"]
            )

            senior = st.selectbox(
                "Senior Citizen", [0, 1]
            )

            partner = st.selectbox(
                "Partner", ["Yes", "No"]
            )

            dependents = st.selectbox(
                "Dependents", ["Yes", "No"]
            )

            tenure = st.slider(
                "Tenure (months)", 0, 72, 12
            )

        with col2:

            st.markdown("**Services Information**")

            phone = st.selectbox(
                "Phone Service", ["Yes", "No"]
            )

            internet = st.selectbox(
                "Internet Service",
                ["DSL", "Fiber optic", "No"]
            )

            multiple_lines = st.selectbox(
                "Multiple Lines",
                ["Yes", "No", "No phone service"]
            )

            online_security = st.selectbox(
                "Online Security",
                ["Yes", "No", "No internet service"]
            )

            online_backup = st.selectbox(
                "Online Backup",
                ["Yes", "No", "No internet service"]
            )

            device_protection = st.selectbox(
                "Device Protection",
                ["Yes", "No", "No internet service"]
            )

            tech_support = st.selectbox(
                "Tech Support",
                ["Yes", "No", "No internet service"]
            )

            streaming_tv = st.selectbox(
                "Streaming TV",
                ["Yes", "No", "No internet service"]
            )

            streaming_movies = st.selectbox(
                "Streaming Movies",
                ["Yes", "No", "No internet service"]
            )

        with col3:

            st.markdown("**Billing Information**")

            contract = st.selectbox(
                "Contract",
                ["Month-to-month", "One year", "Two year"]
            )

            paperless = st.selectbox(
                "Paperless Billing",
                ["Yes", "No"]
            )

            payment = st.selectbox(
                "Payment Method",
                [
                    "Electronic check",
                    "Mailed check",
                    "Bank transfer (automatic)",
                    "Credit card (automatic)"
                ]
            )

            monthly_charges = st.number_input(
                "Monthly Charges",
                min_value=0.0,
                value=70.0
            )

            total_charges = st.number_input(
                "Total Charges",
                min_value=0.0,
                value=840.0
            )

        selected_model = st.selectbox(
            "Select Machine Learning Model",
            list(models.keys())
        )

        submitted = st.form_submit_button(
            "🚀 Predict Customer Churn",
            width="stretch"
        )

    if submitted:

        customer = {
            "gender": gender,
            "SeniorCitizen": senior,
            "Partner": partner,
            "Dependents": dependents,
            "tenure": tenure,
            "PhoneService": phone,
            "MultipleLines": multiple_lines,
            "InternetService": internet,
            "OnlineSecurity": online_security,
            "OnlineBackup": online_backup,
            "DeviceProtection": device_protection,
            "TechSupport": tech_support,
            "StreamingTV": streaming_tv,
            "StreamingMovies": streaming_movies,
            "Contract": contract,
            "PaperlessBilling": paperless,
            "PaymentMethod": payment,
            "MonthlyCharges": monthly_charges,
            "TotalCharges": total_charges
        }

        try:

            prediction, probability = predict_customer(
                customer,
                selected_model
            )

            st.markdown(
                '<div class="section-title">Prediction Results</div>',
                unsafe_allow_html=True
            )

            r1, r2 = st.columns(2)

            with r1:

                if prediction == 1:
                    st.error("⚠️ High churn alert: model predicts churn.")
                else:
                    st.success("✅ Model predicts customer retention.")

            with r2:
                st.metric(
                    "Estimated Churn Probability",
                    f"{probability * 100:.2f}%"
                )

            fig = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=probability * 100,
                    number={"suffix": "%"},
                    title={"text": "Churn Risk Score"},
                    gauge={
                        "axis": {"range": [0, 100]},
                        "bar": {"color": "#2563eb"},
                        "steps": [
                            {"range": [0, 30], "color": "#dcfce7"},
                            {"range": [30, 70], "color": "#fef3c7"},
                            {"range": [70, 100], "color": "#fee2e2"}
                        ]
                    }
                )
            )

            fig.update_layout(
                height=300,
                paper_bgcolor="white",
                margin=dict(t=50, b=10, l=20, r=20)
            )

            st.plotly_chart(fig, width="stretch")

            recommendations = generate_recommendations(customer)

            st.markdown("### Recommended Retention Actions")

            for item in recommendations:
                st.markdown(f"- {item}")

            st.caption(
                "Predictions are estimates from the selected model, "
                "not guarantees of future customer behavior."
            )

        except Exception as error:
            st.error(f"Prediction failed: {error}")


# =========================================================
# RETENTION STRATEGY
# =========================================================

elif page == "Retention Strategy":

    page_header(
        "Retention Strategy Center",
        "Generate practical retention actions based on customer characteristics."
    )

    st.markdown(
        '<div class="section-title">Customer Profile</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        contract = st.selectbox(
            "Contract Type",
            ["Month-to-month", "One year", "Two year"]
        )

        tenure = st.slider(
            "Customer Tenure",
            0, 72, 6
        )

        monthly_charges = st.number_input(
            "Monthly Charges",
            min_value=0.0,
            value=85.0
        )

    with col2:

        tech_support = st.selectbox(
            "Technical Support",
            ["Yes", "No"]
        )

        online_security = st.selectbox(
            "Online Security",
            ["Yes", "No"]
        )

        payment = st.selectbox(
            "Payment Method",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ]
        )

    if st.button("Generate Retention Plan"):

        customer = {
            "Contract": contract,
            "tenure": tenure,
            "MonthlyCharges": monthly_charges,
            "TechSupport": tech_support,
            "OnlineSecurity": online_security,
            "PaymentMethod": payment
        }

        recommendations = generate_recommendations(customer)

        st.markdown("### Suggested Retention Actions")

        for i, recommendation in enumerate(recommendations, 1):

            st.markdown(
                f"""
                <div class="info-card">
                    <b style="color:#2563eb;">ACTION {i}</b><br><br>
                    {recommendation}
                </div>
                """,
                unsafe_allow_html=True
            )


# =========================================================
# FEATURE INTELLIGENCE
# =========================================================

elif page == "Feature Intelligence":

    page_header(
        "Feature Intelligence",
        "Understand which customer characteristics contribute most to model decisions."
    )

    importance_path = REPORT_DIR / "feature_importance.csv"

    if importance_path.exists():

        importance_df = pd.read_csv(importance_path)

        top_n = st.slider(
            "Number of features to display",
            min_value=5,
            max_value=min(30, len(importance_df)),
            value=min(15, len(importance_df))
        )

        top_features = importance_df.head(top_n)

        fig = px.bar(
            top_features.sort_values("Importance"),
            x="Importance",
            y="Feature",
            orientation="h",
            title=f"Top {top_n} Important Features",
            color="Importance",
            color_continuous_scale="Blues"
        )

        fig.update_layout(
            paper_bgcolor="white",
            plot_bgcolor="white",
            height=600
        )

        st.plotly_chart(fig, width="stretch")

        st.markdown("### Complete Feature Importance Table")

        st.dataframe(
            importance_df,
            width="stretch",
            hide_index=True
        )

    else:
        st.warning(
            "Feature importance report not found. "
            "Run: python -m src.explainability.feature_importance"
        )

    shap_path = REPORT_DIR / "shap_summary.png"

    if shap_path.exists():

        st.markdown("### SHAP Explainability")

        st.image(
            str(shap_path),
            caption="SHAP Summary Plot",
            width="stretch"
        )


# =========================================================
# MODEL PERFORMANCE
# =========================================================

elif page == "Model Performance":

    page_header(
        "Model Performance",
        "Compare machine-learning models using classification evaluation metrics."
    )

    report_path = REPORT_DIR / "model_evaluation.csv"

    if report_path.exists():

        results = pd.read_csv(report_path)

        st.markdown("### Evaluation Results")

        st.dataframe(
            results.style.format({
                "Accuracy": "{:.3f}",
                "Precision": "{:.3f}",
                "Recall": "{:.3f}",
                "F1 Score": "{:.3f}",
                "ROC AUC": "{:.3f}"
            }),
            width="stretch",
            hide_index=True
        )

        metric = st.selectbox(
            "Select metric to compare",
            ["Accuracy", "Precision", "Recall", "F1 Score", "ROC AUC"]
        )

        fig = px.bar(
            results,
            x="Model",
            y=metric,
            color="Model",
            title=f"Model Comparison: {metric}",
            text_auto=".3f"
        )

        fig.update_layout(
            paper_bgcolor="white",
            plot_bgcolor="white",
            showlegend=False,
            yaxis_range=[0, 1.05]
        )

        st.plotly_chart(fig, width="stretch")

        best = results.loc[results[metric].idxmax()]

        st.success(
            f"Best model by {metric}: {best['Model']} "
            f"({best[metric]:.3f})"
        )

    else:
        st.warning(
            "Evaluation report not found. "
            "Run: python -m src.models.evaluate_model"
        )


# =========================================================
# DATASET EXPLORER
# =========================================================

elif page == "Dataset Explorer":

    page_header(
        "Dataset Explorer",
        "Explore the original telecom customer dataset."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Dataset Rows",
            f"{df.shape[0]:,}"
        )

    with col2:

        st.metric(
            "Dataset Columns",
            f"{df.shape[1]}"
        )

    st.markdown("### Filter Customers")

    churn_filter = st.selectbox(
        "Churn Status",
        ["All", "Yes", "No"]
    )

    filtered_df = df.copy()

    if churn_filter != "All":
        filtered_df = filtered_df[
            filtered_df["Churn"] == churn_filter
        ]

    st.dataframe(
        filtered_df,
        width="stretch",
        hide_index=True
    )

    st.download_button(
        "Download Filtered Dataset",
        data=filtered_df.to_csv(index=False).encode("utf-8"),
        file_name="churnguard_customer_data.csv",
        mime="text/csv"
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#94a3b8; font-size:12px; padding:10px;">
        🛡️ <b>ChurnGuard AI</b> · Intelligent Customer Retention Platform<br>
        Built with Python, Scikit-learn, Streamlit and Plotly
    </div>
    """,
    unsafe_allow_html=True
)
