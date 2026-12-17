import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio

from pathlib import Path
from datetime import datetime

from src.data.load_data import load_telecom_data
from src.models.predict import predict_churn
from src.recommendations.churn_recommendations import (
    generate_recommendations
)
from src.simulation.revenue_simulation import (
    calculate_revenue_risk
)
from src.simulation.what_if_analysis import (
    simulate_changes
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ChurnGuard AI | Command Center",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

REPORT_DIR = Path("outputs/reports")

CYAN = "#00F5FF"
PURPLE = "#BD70FF"
PINK = "#FF2975"
GREEN = "#39FF88"
YELLOW = "#FFE600"
BACKGROUND = "#060912"
PANEL = "#101827"


# ==========================================
# CYBERPUNK GAMING THEME
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;700;800;900&family=Rajdhani:wght@400;500;600;700&display=swap');

.stApp {
    background:
        radial-gradient(
            ellipse at top right,
            #172344 0%,
            transparent 45%
        ),
        radial-gradient(
            ellipse at bottom left,
            #251239 0%,
            transparent 40%
        ),
        #060912;
    color: #E2E8F0;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    font-family: 'Orbitron', sans-serif !important;
    color: #00F5FF !important;
    text-shadow: 0 0 15px #00F5FF44;
}

p, label {
    font-family: 'Rajdhani', sans-serif;
    font-size: 17px;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #101827,
        #060912
    );
    border-right: 1px solid #00F5FF55;
}

[data-testid="stSidebar"] label {
    font-weight: 600;
}

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 12px;
}

/* HERO BANNER */

.hero-banner {
    background: linear-gradient(
        110deg,
        #101827,
        #172344,
        #24143D
    );
    border: 1px solid #00F5FF66;
    border-left: 5px solid #00F5FF;
    border-radius: 16px;
    padding: 28px;
    margin-bottom: 24px;
    box-shadow: 0 0 25px #00F5FF15;
}

.hero-title {
    font-family: 'Orbitron', sans-serif;
    font-size: clamp(24px, 4vw, 40px);
    font-weight: 900;
    letter-spacing: 3px;
    color: #00F5FF;
    text-shadow: 0 0 20px #00F5FF66;
}

.hero-subtitle {
    color: #BD70FF;
    font-family: 'Rajdhani', sans-serif;
    font-size: 18px;
    letter-spacing: 3px;
    margin-top: 8px;
}

/* METRIC CARDS */

.neon-card {
    background: linear-gradient(
        145deg,
        #101827,
        #0A1020
    );
    border: 1px solid var(--neon);
    border-top: 3px solid var(--neon);
    border-radius: 14px;
    padding: 22px;
    min-height: 145px;
    margin-bottom: 15px;
    box-shadow: 0 0 18px #00000055;
    transition: all 0.3s ease;
}

.neon-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 0 22px var(--neon);
}

.neon-label {
    color: #94A3B8;
    font-family: 'Rajdhani', sans-serif;
    font-size: 15px;
    font-weight: 700;
    letter-spacing: 2px;
}

.neon-value {
    color: var(--neon);
    font-family: 'Orbitron', sans-serif;
    font-size: clamp(20px, 2.5vw, 32px);
    font-weight: 800;
    margin-top: 12px;
    text-shadow: 0 0 14px var(--neon);
    overflow-wrap: anywhere;
}

.neon-description {
    color: #94A3B8;
    font-family: 'Rajdhani', sans-serif;
    font-size: 14px;
    margin-top: 10px;
}

/* STREAMLIT METRICS */

[data-testid="stMetric"] {
    background: #101827;
    border: 1px solid #00F5FF55;
    border-radius: 12px;
    padding: 20px;
}

[data-testid="stMetricValue"] {
    color: #00F5FF;
    font-family: 'Orbitron', sans-serif;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(
        90deg,
        #00F5FF,
        #BD70FF
    );
    color: #060912;
    border: none;
    border-radius: 8px;
    padding: 12px 24px;
    font-family: 'Orbitron', sans-serif;
    font-weight: 800;
    box-shadow: 0 0 15px #00F5FF44;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    color: #060912;
    transform: translateY(-2px);
    box-shadow: 0 0 30px #BD70FF88;
}

/* CHARTS */

[data-testid="stPlotlyChart"] {
    background: #0D1524;
    border: 1px solid #BD70FF44;
    border-radius: 14px;
    padding: 10px;
}

/* TABLES */

[data-testid="stDataFrame"] {
    border: 1px solid #00F5FF44;
    border-radius: 10px;
}

/* SYSTEM STATUS */

.status-online {
    color: #39FF88;
    font-family: 'Orbitron', sans-serif;
    font-size: 12px;
    letter-spacing: 2px;
    padding: 12px;
    border: 1px solid #39FF8844;
    border-radius: 8px;
    background: #39FF8808;
}

.status-dot {
    display: inline-block;
    width: 9px;
    height: 9px;
    background: #39FF88;
    border-radius: 50%;
    margin-right: 8px;
    box-shadow: 0 0 12px #39FF88;
    animation: pulse 2s infinite;
}

@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.3; }
}

/* PROGRESS BAR */

.stProgress > div > div > div > div {
    background: linear-gradient(
        90deg,
        #00F5FF,
        #BD70FF,
        #FF2975
    );
}

/* SCROLLBAR */

::-webkit-scrollbar {
    width: 7px;
}

::-webkit-scrollbar-track {
    background: #060912;
}

::-webkit-scrollbar-thumb {
    background: #00F5FF;
    border-radius: 10px;
}

/* FOOTER */

.custom-footer {
    text-align: center;
    color: #64748B;
    font-family: 'Orbitron', sans-serif;
    font-size: 11px;
    letter-spacing: 2px;
    padding: 25px;
    border-top: 1px solid #00F5FF33;
    margin-top: 30px;
}

@media (prefers-reduced-motion: reduce) {
    .status-dot {
        animation: none;
    }

    .neon-card,
    .stButton > button {
        transition: none;
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# PLOTLY NEON THEME
# ==========================================

pio.templates["cyberpunk"] = go.layout.Template(
    layout=go.Layout(
        paper_bgcolor="#0D1524",
        plot_bgcolor="#0D1524",

        font=dict(
            family="Rajdhani, Arial",
            color="#E2E8F0",
            size=14
        ),

        colorway=[
            CYAN,
            PINK,
            PURPLE,
            GREEN,
            YELLOW
        ],

        title=dict(
            font=dict(
                color=CYAN,
                size=20
            )
        ),

        xaxis=dict(
            gridcolor="#233047",
            linecolor="#334155"
        ),

        yaxis=dict(
            gridcolor="#233047",
            linecolor="#334155"
        ),

        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#E2E8F0")
        ),

        margin=dict(
            l=30,
            r=30,
            t=65,
            b=30
        )
    )
)

pio.templates.default = "cyberpunk"

CHURN_COLORS = {
    "No": CYAN,
    "Yes": PINK
}


# ==========================================
# LOAD DATA
# ==========================================

@st.cache_data
def load_dataset():
    return load_telecom_data()


df = load_dataset()

total_customers = len(df)

churned_customers = int(
    (df["Churn"] == "Yes").sum()
)

retained_customers = int(
    (df["Churn"] == "No").sum()
)

churn_rate = (
    churned_customers / total_customers * 100
)


# ==========================================
# REUSABLE UI COMPONENTS
# ==========================================

def neon_card(label, value, color, description=""):

    st.markdown(
        f"""
        <div class="neon-card" style="--neon:{color}">
            <div class="neon-label">{label}</div>
            <div class="neon-value">{value}</div>
            <div class="neon-description">
                {description}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def hero_banner(title, subtitle):

    st.markdown(
        f"""
        <div class="hero-banner">
            <div class="hero-title">{title}</div>
            <div class="hero-subtitle">
                {subtitle}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def show_chart(fig):

    st.plotly_chart(
        fig,
        use_container_width=True,
        theme=None
    )


def show_image(filename):

    path = REPORT_DIR / filename

    if path.exists():
        st.image(
            str(path),
            use_container_width=True
        )
    else:
        st.warning(
            f"Report not found: {filename}"
        )


def select_customer():

    customer_id = st.selectbox(
        "SELECT CUSTOMER ID",
        df["customerID"].tolist()
    )

    customer = df.loc[
        df["customerID"] == customer_id
    ].iloc[0].to_dict()

    customer.pop("Churn", None)

    return customer


def risk_gauge(probability, title="CHURN THREAT"):

    percentage = probability * 100

    if probability >= 0.75:
        color = PINK
    elif probability >= 0.50:
        color = "#FF8C00"
    elif probability >= 0.30:
        color = YELLOW
    else:
        color = GREEN

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=percentage,

            number=dict(
                suffix="%",
                font=dict(
                    color=color,
                    size=48
                )
            ),

            title=dict(
                text=title,
                font=dict(
                    color=CYAN,
                    size=20
                )
            ),

            gauge=dict(
                axis=dict(
                    range=[0, 100],
                    tickcolor="#94A3B8"
                ),

                bar=dict(color=color),

                bgcolor="#101827",

                borderwidth=1,
                bordercolor="#334155",

                steps=[
                    dict(
                        range=[0, 30],
                        color="#123B2A"
                    ),
                    dict(
                        range=[30, 50],
                        color="#49451B"
                    ),
                    dict(
                        range=[50, 75],
                        color="#492C19"
                    ),
                    dict(
                        range=[75, 100],
                        color="#48152D"
                    )
                ]
            )
        )
    )

    fig.update_layout(height=330)

    return fig


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown("""
    <div style="text-align:center; padding:15px;">
        <div style="font-size:65px;">🛡️</div>
        <div style="
            font-family:Orbitron;
            color:#00F5FF;
            font-size:23px;
            font-weight:900;
            text-shadow:0 0 15px #00F5FF;
        ">
            CHURNGUARD
        </div>
        <div style="
            color:#BD70FF;
            letter-spacing:6px;
            font-size:15px;
        ">
            A I
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="status-online">
        <span class="status-dot"></span>
        DASHBOARD ACTIVE
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.caption("COMMAND CENTER")

    page = st.radio(
        "Navigation",
        [
            "🎮 Mission Control",
            "🎯 Threat Detection",
            "🏆 AI Leaderboard",
            "🧠 Neural Intelligence",
            "🛡️ Defense Protocol",
            "⚡ Simulation Lab"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.caption("SYSTEM INFORMATION")

    st.write("🟢 Domain: Telecom")
    st.write("🟢 Primary: Logistic Regression")
    st.write("🟢 Models: 3")
    st.write("🟢 Version: 1.0")

    st.divider()

    st.caption("SESSION DATE")

    st.write(
        datetime.now().strftime("%d %B %Y")
    )


# ==========================================
# PAGE 1: MISSION CONTROL
# ==========================================

if page == "🎮 Mission Control":

    hero_banner(
        "MISSION CONTROL",
        "CUSTOMER INTELLIGENCE // COMMAND CENTER"
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        neon_card(
            "TOTAL CUSTOMERS",
            f"{total_customers:,}",
            CYAN,
            "Customer database"
        )

    with c2:
        neon_card(
            "CHURNED CUSTOMERS",
            f"{churned_customers:,}",
            PINK,
            "Historical churn"
        )

    with c3:
        neon_card(
            "RETAINED CUSTOMERS",
            f"{retained_customers:,}",
            GREEN,
            "Historical retention"
        )

    with c4:
        neon_card(
            "CHURN RATE",
            f"{churn_rate:.2f}%",
            PURPLE,
            "Dataset churn rate"
        )

    st.subheader("CUSTOMER INTELLIGENCE")

    left, right = st.columns(2)

    with left:

        fig = px.pie(
            df,
            names="Churn",
            hole=0.72,
            title="CUSTOMER DISTRIBUTION",
            color="Churn",
            color_discrete_map=CHURN_COLORS
        )

        fig.update_traces(
            textinfo="percent",
            marker=dict(
                line=dict(
                    color=BACKGROUND,
                    width=4
                )
            )
        )

        fig.add_annotation(
            text=f"{churn_rate:.1f}%<br>CHURN",
            x=0.5,
            y=0.5,
            showarrow=False,
            font=dict(
                size=24,
                color=PINK
            )
        )

        fig.update_layout(height=400)

        show_chart(fig)

    with right:

        fig = px.histogram(
            df,
            x="Contract",
            color="Churn",
            barmode="group",
            title="CONTRACT THREAT ANALYSIS",
            color_discrete_map=CHURN_COLORS
        )

        fig.update_layout(height=400)

        show_chart(fig)

    left, right = st.columns(2)

    with left:

        fig = px.histogram(
            df,
            x="tenure",
            color="Churn",
            nbins=25,
            title="CUSTOMER TENURE ANALYSIS",
            color_discrete_map=CHURN_COLORS
        )

        show_chart(fig)

    with right:

        fig = px.box(
            df,
            x="Churn",
            y="MonthlyCharges",
            color="Churn",
            title="MONTHLY REVENUE ANALYSIS",
            color_discrete_map=CHURN_COLORS
        )

        show_chart(fig)

    st.subheader("SERVICE INTELLIGENCE")

    fig = px.histogram(
        df,
        x="InternetService",
        color="Churn",
        barmode="group",
        title="INTERNET SERVICE VS CHURN",
        color_discrete_map=CHURN_COLORS
    )

    show_chart(fig)

    with st.expander("VIEW CUSTOMER DATABASE"):

        st.dataframe(
            df,
            use_container_width=True
        )


# ==========================================
# PAGE 2: THREAT DETECTION
# ==========================================

elif page == "🎯 Threat Detection":

    hero_banner(
        "THREAT DETECTION",
        "AI-POWERED CUSTOMER CHURN SCANNER"
    )

    customer = select_customer()

    c1, c2, c3 = st.columns(3)

    with c1:
        neon_card(
            "MONTHLY CHARGES",
            f"${customer['MonthlyCharges']:.2f}",
            CYAN
        )

    with c2:
        neon_card(
            "CUSTOMER TENURE",
            f"{customer['tenure']} Months",
            PURPLE
        )

    with c3:
        neon_card(
            "CONTRACT",
            customer["Contract"],
            GREEN
        )

    with st.expander("VIEW CUSTOMER PROFILE"):

        st.dataframe(
            pd.DataFrame([customer]),
            use_container_width=True
        )

    if st.button(
        "🎯 INITIATE AI SCAN",
        use_container_width=True
    ):

        with st.spinner(
            "Running customer threat analysis..."
        ):
            result = predict_churn(customer)

        probability = result["probability"]

        left, right = st.columns(2)

        with left:

            show_chart(
                risk_gauge(probability)
            )

        with right:

            if probability >= 0.75:
                risk_level = "CRITICAL"
                color = PINK

            elif probability >= 0.50:
                risk_level = "HIGH"
                color = "#FF8C00"

            elif probability >= 0.30:
                risk_level = "MEDIUM"
                color = YELLOW

            else:
                risk_level = "LOW"
                color = GREEN

            neon_card(
                "THREAT LEVEL",
                risk_level,
                color,
                result["model"]
            )

            neon_card(
                "CHURN PROBABILITY",
                f"{probability * 100:.2f}%",
                color
            )

        if result["prediction"] == 1:
            st.error(
                "⚠️ ALERT: Customer is predicted to churn."
            )
        else:
            st.success(
                "🛡️ Customer is predicted to stay."
            )

        st.subheader("MULTI-MODEL INTELLIGENCE")

        model_results = []

        for name, values in result["all_models"].items():

            model_results.append({
                "Model": name,
                "Churn Probability":
                    values["churn_probability"],
                "Prediction":
                    values["churn_status"]
            })

        comparison = pd.DataFrame(model_results)

        fig = px.bar(
            comparison,
            x="Model",
            y="Churn Probability",
            color="Model",
            text_auto=".2f",
            range_y=[0, 100],
            title="MODEL PREDICTION COMPARISON"
        )

        show_chart(fig)

        st.dataframe(
            comparison,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("REVENUE IMPACT")

        revenue = calculate_revenue_risk(
            float(customer["MonthlyCharges"]),
            probability
        )

        revenue_columns = st.columns(
            len(revenue)
        )

        for i, (key, value) in enumerate(
            revenue.items()
        ):

            with revenue_columns[i]:

                neon_card(
                    key.upper(),
                    f"${value:,.2f}",
                    [CYAN, PINK, GREEN][i % 3]
                )

        st.caption(
            "Revenue estimates are illustrative "
            "and depend on simulation assumptions."
        )


# ==========================================
# PAGE 3: AI LEADERBOARD
# ==========================================

elif page == "🏆 AI Leaderboard":

    hero_banner(
        "AI LEADERBOARD",
        "MACHINE LEARNING PERFORMANCE ARENA"
    )

    report_path = (
        REPORT_DIR / "model_evaluation.csv"
    )

    if report_path.exists():

        results = pd.read_csv(report_path)

        results.columns = (
            results.columns.str.strip()
        )

        st.dataframe(
            results,
            use_container_width=True,
            hide_index=True
        )

        if {
            "Model", "Accuracy"
        }.issubset(results.columns):

            ranked = results.sort_values(
                "Accuracy",
                ascending=False
            )

            columns = st.columns(
                min(3, len(ranked))
            )

            medals = ["🥇", "🥈", "🥉"]

            colors = [YELLOW, CYAN, PURPLE]

            for i, (_, row) in enumerate(
                ranked.head(3).iterrows()
            ):

                accuracy = float(row["Accuracy"])

                if accuracy <= 1:
                    accuracy *= 100

                with columns[i]:

                    neon_card(
                        f"{medals[i]} {row['Model']}",
                        f"{accuracy:.2f}%",
                        colors[i],
                        "Accuracy ranking"
                    )

            fig = px.bar(
                ranked,
                x="Model",
                y="Accuracy",
                color="Model",
                text_auto=".3f",
                title="MODEL ACCURACY BATTLE"
            )

            show_chart(fig)

    else:

        st.warning(
            "Model evaluation report not found."
        )

    st.subheader("PERFORMANCE ANALYTICS")

    tab1, tab2, tab3 = st.tabs([
        "ROC Curve",
        "Precision-Recall",
        "Model Comparison"
    ])

    with tab1:
        show_image("roc_curve.png")

    with tab2:
        show_image("precision_recall_curve.png")

    with tab3:
        show_image("model_comparison.png")

    st.subheader("CONFUSION MATRIX")

    model_name = st.selectbox(
        "SELECT AI MODEL",
        [
            "logistic_regression",
            "random_forest",
            "decision_tree"
        ]
    )

    show_image(
        f"{model_name}_confusion_matrix.png"
    )

    st.caption(
        "Accuracy rankings do not establish "
        "the final best model. Cross-validation "
        "and final model selection are pending."
    )


# ==========================================
# PAGE 4: NEURAL INTELLIGENCE
# ==========================================

elif page == "🧠 Neural Intelligence":

    hero_banner(
        "NEURAL INTELLIGENCE",
        "EXPLAINABLE AI // SHAP ANALYSIS"
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        neon_card(
            "EXPLAINABILITY",
            "SHAP",
            CYAN
        )

    with c2:
        neon_card(
            "MODEL",
            "LOGISTIC",
            PURPLE
        )

    with c3:
        neon_card(
            "FEATURES",
            "56",
            GREEN
        )

    tab1, tab2, tab3 = st.tabs([
        "Feature Importance",
        "SHAP Summary",
        "Customer Explanation"
    ])

    with tab1:

        st.subheader("GLOBAL FEATURE IMPORTANCE")

        show_image(
            "shap_feature_importance.png"
        )

        shap_csv = (
            REPORT_DIR /
            "shap_feature_importance.csv"
        )

        if shap_csv.exists():

            importance = pd.read_csv(shap_csv)

            st.dataframe(
                importance,
                use_container_width=True,
                hide_index=True
            )

    with tab2:

        st.subheader("FEATURE IMPACT ANALYSIS")

        show_image("shap_summary.png")

    with tab3:

        st.subheader("INDIVIDUAL CUSTOMER ANALYSIS")

        show_image(
            "shap_customer_explanation.png"
        )

        st.caption(
            "This is a saved example customer "
            "explanation, not a live prediction."
        )

    st.info(
        "SHAP explains how features influence "
        "model predictions. It does not establish "
        "causal relationships. Logistic Regression "
        "SHAP values are expressed in log-odds."
    )


# ==========================================
# PAGE 5: DEFENSE PROTOCOL
# ==========================================

elif page == "🛡️ Defense Protocol":

    hero_banner(
        "DEFENSE PROTOCOL",
        "INTELLIGENT CUSTOMER RETENTION ENGINE"
    )

    customer = select_customer()

    with st.expander("CUSTOMER INTELLIGENCE FILE"):

        st.dataframe(
            pd.DataFrame([customer]),
            use_container_width=True
        )

    if st.button(
        "🛡️ GENERATE DEFENSE STRATEGY",
        use_container_width=True
    ):

        with st.spinner(
            "Generating retention strategies..."
        ):

            prediction = predict_churn(customer)

            probability = prediction["probability"]

            result = generate_recommendations(
                customer,
                probability
            )

        c1, c2 = st.columns(2)

        with c1:

            show_chart(
                risk_gauge(probability)
            )

        with c2:

            neon_card(
                "CHURN PROBABILITY",
                f"{probability * 100:.2f}%",
                PINK
            )

            neon_card(
                "RISK LEVEL",
                result["Risk Level"],
                PURPLE
            )

        st.subheader("RECOMMENDED DEFENSE ACTIONS")

        for i, recommendation in enumerate(
            result["Recommendations"],
            start=1
        ):

            st.info(
                f"PROTOCOL {i:02d} — {recommendation}"
            )

        st.caption(
            "Recommendations are rule-based "
            "suggestions, not guaranteed outcomes."
        )


# ==========================================
# PAGE 6: SIMULATION LAB
# ==========================================

elif page == "⚡ Simulation Lab":

    hero_banner(
        "SIMULATION LAB",
        "WHAT-IF ANALYSIS // RETENTION EXPERIMENTS"
    )

    customer = select_customer()

    st.subheader("CONFIGURE EXPERIMENT")

    left, right = st.columns(2)

    with left:

        new_charges = st.slider(
            "MONTHLY CHARGES ($)",
            min_value=0.0,
            max_value=150.0,
            value=float(
                customer["MonthlyCharges"]
            ),
            step=0.5
        )

        contracts = [
            "Month-to-month",
            "One year",
            "Two year"
        ]

        new_contract = st.selectbox(
            "CONTRACT TYPE",
            contracts,
            index=contracts.index(
                customer["Contract"]
            )
        )

    with right:

        if customer["InternetService"] == "No":

            support_options = [
                "No internet service"
            ]

        else:

            support_options = [
                "No",
                "Yes"
            ]

        new_support = st.selectbox(
            "TECHNICAL SUPPORT",
            support_options,
            index=support_options.index(
                customer["TechSupport"]
            )
        )

        st.info(
            "Modify customer attributes to "
            "simulate a retention strategy."
        )

    if st.button(
        "⚡ EXECUTE SIMULATION",
        use_container_width=True
    ):

        changes = {
            "MonthlyCharges": new_charges,
            "Contract": new_contract,
            "TechSupport": new_support
        }

        with st.spinner(
            "Calculating alternative scenario..."
        ):

            result = simulate_changes(
                customer,
                changes
            )

        original = result[
            "Original Probability"
        ]

        modified = result[
            "Modified Probability"
        ]

        reduction = result["Risk Reduction"]

        c1, c2, c3 = st.columns(3)

        with c1:

            neon_card(
                "ORIGINAL THREAT",
                f"{original:.2f}%",
                PINK
            )

        with c2:

            neon_card(
                "MODIFIED THREAT",
                f"{modified:.2f}%",
                CYAN
            )

        with c3:

            neon_card(
                "RISK REDUCTION",
                f"{reduction:+.2f} pp",
                GREEN if reduction >= 0 else PINK
            )

        left, right = st.columns(2)

        with left:

            show_chart(
                risk_gauge(
                    original / 100,
                    "BEFORE INTERVENTION"
                )
            )

        with right:

            show_chart(
                risk_gauge(
                    modified / 100,
                    "AFTER INTERVENTION"
                )
            )

        comparison = pd.DataFrame({
            "Scenario": [
                "Original",
                "Modified"
            ],

            "Churn Probability": [
                original,
                modified
            ]
        })

        fig = px.bar(
            comparison,
            x="Scenario",
            y="Churn Probability",
            color="Scenario",
            text_auto=".2f",
            range_y=[0, 100],

            color_discrete_map={
                "Original": PINK,
                "Modified": CYAN
            },

            title="SIMULATION RESULTS"
        )

        show_chart(fig)

        if reduction > 0:

            st.success(
                f"SIMULATION RESULT: Predicted risk "
                f"decreased by {reduction:.2f} "
                "percentage points."
            )

        elif reduction < 0:

            st.error(
                "SIMULATION RESULT: Predicted "
                "churn risk increased."
            )

        else:

            st.info(
                "SIMULATION RESULT: No change "
                "in predicted churn risk."
            )

        st.subheader("REVENUE SCENARIO")

        original_revenue = (
            float(customer["MonthlyCharges"])
            * (1 - original / 100)
        )

        modified_revenue = (
            new_charges
            * (1 - modified / 100)
        )

        revenue_difference = (
            modified_revenue - original_revenue
        )

        c1, c2, c3 = st.columns(3)

        with c1:

            neon_card(
                "BASELINE REVENUE",
                f"${original_revenue:.2f}",
                CYAN
            )

        with c2:

            neon_card(
                "SCENARIO REVENUE",
                f"${modified_revenue:.2f}",
                PURPLE
            )

        with c3:

            neon_card(
                "REVENUE DIFFERENCE",
                f"${revenue_difference:+.2f}",
                GREEN
                if revenue_difference >= 0
                else PINK
            )

        st.caption(
            "Illustrative monthly-charge-weighted "
            "retention estimates. Predictions are "
            "not causal or guaranteed financial "
            "outcomes."
        )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="custom-footer">
    CHURNGUARD AI v1.0
    <br><br>
    MACHINE LEARNING //
    EXPLAINABLE AI //
    CUSTOMER INTELLIGENCE
    <br><br>
    <span style="color:#39FF88;">
        ● COMMAND CENTER ACTIVE
    </span>
</div>
""", unsafe_allow_html=True)
