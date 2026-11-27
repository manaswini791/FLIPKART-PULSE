# FLIPKART PULSE
### E-commerce Customer Experience & Operational Risk Intelligence

An end-to-end data analytics and machine learning portfolio project
exploring e-commerce delivery performance, customer experience,
seller operations and late-delivery risk.

> **Dataset disclaimer:** This project uses the Brazilian Olist
> e-commerce benchmark dataset. It does not contain actual Flipkart
> operational data. Flipkart Pulse is the project name.

## Project Objectives

- Assess e-commerce data quality.
- Analyse order and delivery performance.
- Identify regional and seller-level delivery risks.
- Study customer reviews and payment behaviour.
- Develop an experimental late-delivery prediction model.
- Communicate findings through Power BI dashboards.

## Technology Stack

| Area | Technology |
|---|---|
| Programming | Python |
| Data analysis | Pandas, NumPy |
| Database | DuckDB |
| Querying | SQL |
| Machine learning | Scikit-learn |
| Business intelligence | Power BI |

## Project Workflow

1. Data ingestion and inspection.
2. Data quality assessment.
3. Data cleaning and transformation.
4. Analytical modelling using DuckDB and SQL.
5. Exploratory and operational analysis.
6. Late-delivery model development.
7. Power BI dashboard development.

## Power BI Dashboards

1. Executive Operations Command Centre
2. Delivery & Logistics Intelligence
3. Returns & Customer Experience
4. Predictive Risk & Decision Intelligence

The third dashboard analyses customer reviews and payment
behaviour. The Olist dataset does not provide comprehensive
return, RTO or refund information.

## Machine Learning Evaluation

The final Logistic Regression model was selected using
validation data and evaluated on a separate chronological
test set.

| Metric | Test result |
|---|---:|
| Accuracy | 84.19% |
| Precision | 9.61% |
| Recall | 23.67% |
| F1 Score | 13.67% |
| ROC AUC | 0.7176 |
| PR AUC | 0.1138 |
| Classification threshold | 0.68 |

The model is experimental and is not production-ready.
Its precision and recall indicate that further improvement
is necessary.

## Repository Structure

- `notebooks/` - Reproducible analysis notebooks.
- `sql/` - Analytical SQL queries.
- `python_scripts/` - Data processing and utility scripts.
- `machine_learning/` - Model artifacts and configuration.
- `reports/` - Selected analytical outputs.
- `visualizations/` - Project charts and images.
- `powerbi/` - Power BI dashboard.
- `docs/` - Project documentation.

## Dataset

The project uses the public Brazilian Olist e-commerce
benchmark dataset. Obtain the dataset separately before
running the analysis. Raw dataset files are not included.

## Limitations

- The dataset represents Brazilian e-commerce, not Flipkart.
- Historical relationships do not establish causation.
- The prediction model has limited late-delivery detection
  performance.
- Model predictions are experimental and should not be
  used as operational decisions.

## Future Improvements

- Improve model recall and precision.
- Add model explainability.
- Evaluate on newer data.
- Improve operational risk indicators.
- Expand dashboard drill-through and reporting.

## Disclaimer

FLIPKART PULSE is an independent academic and portfolio
project. It is not affiliated with Flipkart.
