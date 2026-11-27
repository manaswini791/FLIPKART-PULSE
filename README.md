# FLIPKART PULSE
### E-commerce Customer Experience & Operational Risk Intelligence

An end-to-end data analytics and machine learning portfolio project exploring e-commerce delivery performance, customer satisfaction, seller operations and late-delivery risk.

> **Dataset disclaimer:** This project uses the Brazilian Olist e-commerce benchmark dataset. It does not contain actual Flipkart operational data. FLIPKART PULSE is the project name.

---

## Project Overview

FLIPKART PULSE demonstrates how data analytics, SQL, Python, machine learning and business intelligence can be combined to understand e-commerce operations.

The project analyses order-level and delivery-level information to identify operational patterns, evaluate customer experience and explore late-delivery prediction.

## Project Objectives

- Evaluate data quality and identify timestamp anomalies.
- Analyse order and delivery performance.
- Identify regional and seller-level delivery patterns.
- Understand customer reviews and payment behaviour.
- Explore freight-cost and delivery-performance relationships.
- Develop an experimental late-delivery prediction model.
- Present business insights through interactive Power BI dashboards.

## Technology Stack

| Area | Tools |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Database | DuckDB |
| Querying | SQL |
| Machine Learning | Scikit-learn |
| Visualisation | Matplotlib |
| Business Intelligence | Power BI |
| Version Control | Git, GitHub |

## Project Workflow

1. Data ingestion and database preparation.
2. Data quality assessment and validation.
3. Data cleaning and transformation.
4. Analytical modelling using DuckDB and SQL.
5. Python-based analysis and visualisation.
6. Experimental late-delivery prediction.
7. Power BI dashboard development.
8. Business interpretation and reporting.

## Key Analytical Findings

| Metric | Result |
|---|---:|
| Total Orders | 99,441 |
| Delivered Orders | 96,478 |
| Trusted Delivered Orders | 96,282 |
| On-Time Orders | 88,459 |
| Late Orders | 7,823 |
| On-Time Delivery Rate | 91.87% |
| Late Delivery Rate | 8.13% |
| Average Delivery Time | 12.57 days |
| Average Review Score | 4.09 / 5 |

These figures are calculated from the Olist dataset using the project's delivery-quality rules.

---

## Python Data Visualizations

The following charts were generated using Python, Pandas and Matplotlib.

### 1. Delivery Performance Distribution

![Delivery Performance](visualizations/01_delivery_performance.png)

### 2. State-Wise Late Delivery Analysis

![State Late Delivery](visualizations/02_state_late_delivery.png)

### 3. Category-Wise Late Delivery Analysis

![Category Late Delivery](visualizations/03_category_late_delivery.png)

### 4. Customer Satisfaction by Delivery Status

![Customer Satisfaction](visualizations/04_customer_satisfaction.png)

### 5. Payment Method Analysis

![Payment Analysis](visualizations/05_payment_analysis.png)

### 6. Freight Cost Band Analysis

![Freight Analysis](visualizations/06_freight_analysis.png)

---

## Power BI Dashboard

The project contains four dashboard pages:

1. **Executive Operations Command Centre** – Overall order and delivery KPIs.
2. **Delivery & Logistics Intelligence** – Regional, seller and delivery performance.
3. **Customer Experience** – Review scores, satisfaction and payment behaviour.
4. **Predictive Risk & Decision Intelligence** – Experimental model evaluation and risk insights.

Power BI file: `powerbi/FLIPKART_PULSE_Dashboard.pbix`

The Customer Experience page does not claim actual returns or RTO analysis because the dataset does not provide comprehensive return, RTO or refund records.

## Power BI Dashboard Showcase

### 1. Executive Operations Command Centre

![Executive Dashboard](visualizations/dashboard/01_executive_dashboard.png)

### 2. Delivery & Logistics Intelligence

![Delivery Dashboard](visualizations/dashboard/02_delivery_dashboard.png)

### 3. Customer Experience

![Customer Experience Dashboard](visualizations/dashboard/03_customer_experience.png)

### 4. Predictive Risk & Decision Intelligence

![Predictive Risk Dashboard](visualizations/dashboard/04_predictive_risk.png)

These dashboards use the Brazilian Olist e-commerce benchmark dataset.
The Customer Experience page analyses reviews, satisfaction and
payment behaviour; it does not represent comprehensive returns or RTO.
The predictive model is experimental and is not production-ready.

## SQL Analytics

Six SQL scripts are included:

- Data quality analysis
- Delivery performance analysis
- Seller performance analysis
- Category performance analysis
- Customer analysis
- Business KPI analysis

**SQL validation:** 23 SQL statements executed successfully.

## Machine Learning – Late Delivery Prediction

A Logistic Regression model was developed to explore late-delivery risk.

The final model was evaluated using a separate chronological test set.

| Metric | Test Result |
|---|---:|
| Accuracy | 84.19% |
| Precision | 9.61% |
| Recall | 23.67% |
| F1 Score | 13.67% |
| ROC AUC | 0.7176 |
| PR AUC | 0.1138 |
| Classification Threshold | 0.68 |

**Model interpretation:** The model demonstrates some ability to distinguish late deliveries, but its precision and recall remain limited. It is experimental and is not suitable for production decisions.

## Repository Structure

```text
FLIPKART-PULSE/
│
├── machine_learning/
├── powerbi/
│   └── FLIPKART_PULSE_Dashboard.pbix
├── python_scripts/
│   └── flipkart_pulse_analysis.py
├── reports/
│   └── python_analysis_outputs/
├── sql/
│   ├── 01_data_quality.sql
│   ├── 02_delivery_analysis.sql
│   ├── 03_seller_analysis.sql
│   ├── 04_category_analysis.sql
│   ├── 05_customer_analysis.sql
│   └── 06_business_kpis.sql
├── visualizations/
│   ├── 01_delivery_performance.png
│   ├── 02_state_late_delivery.png
│   ├── 03_category_late_delivery.png
│   ├── 04_customer_satisfaction.png
│   ├── 05_payment_analysis.png
│   └── 06_freight_analysis.png
├── .gitignore
└── README.md
```

## Dataset

This project uses the public Brazilian Olist e-commerce benchmark dataset.

The dataset must be obtained separately before reproducing the analysis. Raw datasets and the DuckDB database are not included in the repository.

## Limitations

- The dataset represents Brazilian e-commerce, not Flipkart.
- The dataset does not contain comprehensive returns, RTO or refund information.
- Historical relationships do not establish causation.
- Seller-level rates can be unstable for sellers with very few orders.
- The late-delivery prediction model has limited precision and recall.
- Model predictions are experimental and should not be used as operational decisions.

## Future Improvements

- Improve late-delivery model performance.
- Add model explainability using SHAP.
- Explore additional machine learning algorithms.
- Improve dashboard drill-through and interactivity.
- Add reproducible exploratory data analysis notebooks.
- Develop more robust operational risk indicators.

## Disclaimer

FLIPKART PULSE is an independent academic and portfolio project. It is not affiliated with, sponsored by or endorsed by Flipkart.

---

**Built with Python, SQL, Machine Learning and Power BI.**
