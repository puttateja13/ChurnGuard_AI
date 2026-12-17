# ChurnGuard AI

## Intelligent Customer Churn Prediction and Retention System

ChurnGuard AI is a machine learning-based customer analytics system designed to predict telecom customer churn, explain model predictions, recommend retention strategies, and estimate potential revenue impact.

## Key Features

- Customer churn prediction
- Automated data preprocessing
- Feature engineering
- Machine learning model comparison
- Explainable AI using SHAP
- Personalized retention recommendations
- What-if analysis
- Revenue risk simulation
- Interactive Streamlit dashboard

## Technology Stack

- Python 3.12
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- SHAP
- Plotly
- Streamlit
- Joblib

## Dataset

IBM Telco Customer Churn Dataset

- Total customers: 7,043
- Original columns: 21
- Engineered dataset columns: 26
- Processed model features: 56

## Initial Model Performance

| Model | Accuracy |
|---|---:|
| Logistic Regression | 79.99% |
| Random Forest | 76.58% |
| Decision Tree | 72.53% |

## Installation

Install dependencies:

`python -m pip install -r requirements.txt`

Train models:

`python -m src.models.train_model`

Evaluate models:

`python -m src.models.evaluate_model`

Launch application:

`python -m streamlit run app.py`

## Future Enhancements

- Banking and e-commerce dataset integration
- Advanced model optimization
- Real-time customer monitoring
- Automated retention campaigns
- Database integration
- REST API integration

## Limitations

Retention recommendations are rule-based. Revenue simulations depend on assumed retention success rates. What-if predictions do not establish causal relationships. Final model selection and cross-validation are pending.