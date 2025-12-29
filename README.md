# Data Science Automation Pipeline

A production-ready automated forecasting and reporting system built with Python. This project demonstrates end-to-end data science workflow automation — from raw data ingestion to client-ready PDF reports.

## Project Overview

This pipeline transforms raw sales data into professional HTML/PDF reports with a single command, demonstrating the full lifecycle from data engineering to stakeholder delivery.

### The Problem

Manual reporting workflows are:
- **Time-consuming** — repetitive data pulls, copy-paste into reports
- **Error-prone** — manual steps introduce inconsistencies
- **Not scalable** — 10 reports = 10x the work

### The Solution

An automated Python pipeline:

```
Raw Data → Database → Forecast → Reports → HTML/PDF
   ↓           ↓          ↓          ↓         ↓
 Excel     SQLite     ARIMA    Papermill  NBConvert
```

**One command generates all forecasts and client-ready reports.**

---

## Technical Skills Demonstrated

| Category | Technologies |
|----------|-------------|
| **Data Engineering** | SQLAlchemy, SQLite, pandas |
| **Time Series** | sktime, ARIMA forecasting |
| **Visualization** | plotnine (ggplot2-style) |
| **Automation** | Papermill, nbconvert, Playwright |
| **Software Engineering** | Custom Python package, method chaining, decorators |

---

## Key Deliverables

### 1. `my_pandas_extensions` — Reusable Python Package

A custom pandas extension package with method chaining support:

```python
from my_pandas_extensions.database import collect_data, read_forecast_from_database
from my_pandas_extensions.timeseries import summarize_by_time
from my_pandas_extensions.forecasting import arima_forecast, plot_forecast
from my_pandas_extensions.reporting import run_reports

# Full pipeline in one chain
df = collect_data()

df \
    .summarize_by_time(
        date_column="order_date",
        value_column="total_price",
        rule="M"
    ) \
    .arima_forecast(h=12, sp=12) \
    .plot_forecast()
```

### 2. Automated Report Generation

Generate parameterized Jupyter notebooks converted to multiple formats:

```python
run_reports(
    data=df,
    id_sets=[["Total Revenue"], ["Mountain", "Road"]],
    report_titles=["Executive Summary", "Category Analysis"],
    directory="monthly_reports/",
    convert_to_html=True,
    convert_to_pdf=True
)
```

**Output:**
- `.ipynb` — Interactive Jupyter notebooks
- `.html` — Web-viewable reports (code cells removed)
- `.pdf` — Print-ready documents

### 3. Database Backend

SQLite storage for reproducibility and audit trails:
- `write_forecast_to_database()` — Persist forecast results
- `read_forecast_from_database()` — Retrieve for reporting

---

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    my_pandas_extensions                      │
├─────────────┬─────────────┬──────────────┬─────────────────┤
│ database.py │timeseries.py│forecasting.py│   reporting.py  │
│             │             │              │                 │
│ collect_    │ summarize_  │ arima_       │ run_reports()   │
│ data()      │ by_time()   │ forecast()   │ → .ipynb        │
│             │             │              │ → .html         │
│ write/read  │             │ plot_        │ → .pdf          │
│ _forecast() │             │ forecast()   │                 │
└─────────────┴─────────────┴──────────────┴─────────────────┘
```

---

## Project Structure

```
data-science-automation/
├── my_pandas_extensions/    # Reusable Python package
│   ├── database.py          # Data collection & DB I/O
│   ├── timeseries.py        # Time aggregation
│   ├── forecasting.py       # ARIMA & visualization
│   ├── reporting.py         # Report generation
│   └── template/            # Jupyter report template
├── course/
│   ├── notebooks/           # Teaching notebooks (10 modules)
│   └── scripts/             # Module scripts
├── automation/              # Entry-point scripts
├── data/                    # SQLite database & source files
└── docs/                    # Course reference materials
```

---

## Getting Started

### Prerequisites

```bash
# Create conda environment
conda create -n ds4b_101p python=3.8
conda activate ds4b_101p

# Install dependencies
pip install pandas numpy sqlalchemy plotnine sktime papermill nbconvert
pip install 'nbconvert[webpdf]'
playwright install chromium
```

### Quick Start

```python
# 1. Collect data
from my_pandas_extensions.database import collect_data
df = collect_data()

# 2. Generate forecasts
from my_pandas_extensions.timeseries import summarize_by_time
from my_pandas_extensions.forecasting import arima_forecast

forecast_df = df \
    .summarize_by_time(date_column="order_date", value_column="total_price", rule="M") \
    .arima_forecast(h=12, sp=12)

# 3. Create reports
from my_pandas_extensions.reporting import run_reports

run_reports(
    data=forecast_df,
    id_sets=[["Total Revenue"]],
    report_titles=["Sales Forecast Report"],
    convert_to_html=True,
    convert_to_pdf=True
)
```

---

## Business Value

| Metric | Impact |
|--------|--------|
| **Speed** | Generate 10+ reports in seconds vs. hours manually |
| **Consistency** | Same methodology applied across all forecasts |
| **Scalability** | Add new segments without code changes |
| **Reproducibility** | Database-backed, version-controlled pipeline |

---

## Future Integrations & Extensions

This project serves as a foundation that can be extended for production environments.

### Integration Opportunities

#### 1. Data Source Connectors

Extend `collect_data()` to pull from enterprise sources:

| Source Type | Use Case |
|-------------|----------|
| Snowflake / BigQuery | Enterprise data warehouses |
| REST APIs | ERP systems (SAP, NetSuite), CRMs (Salesforce) |
| SharePoint / Google Drive | Business user uploads |
| Streaming (Kafka) | Real-time sales data |

#### 2. Workflow Orchestration

Replace manual execution with scheduled pipelines:

| Tool | Integration Approach |
|------|---------------------|
| **Apache Airflow** | DAG with tasks: `collect → forecast → report → notify` |
| **Prefect / Dagster** | Python-native orchestration with retries and monitoring |
| **GitHub Actions** | CI/CD triggered reports on schedule or data changes |
| **Azure Data Factory** | Enterprise pipeline with managed scheduling |

#### 3. Report Distribution

Automate delivery to stakeholders:

| Channel | Implementation |
|---------|---------------|
| **Email** | `smtplib` or SendGrid API with PDF attachments |
| **Slack** | Webhook to post HTML links or summaries |
| **Teams** | Power Automate connector |
| **SharePoint** | `Office365-REST-Python-Client` for upload |
| **S3 + CloudFront** | Host HTML reports as internal web dashboard |

#### 4. BI Platform Integration

Connect forecasts to visualization tools:

| Platform | Integration |
|----------|-------------|
| **Power BI** | Write forecasts to SQL/Snowflake → DirectQuery |
| **Tableau** | Publish to Tableau Server via REST API |
| **Looker** | Push to BigQuery → LookML model |
| **Streamlit** | Build interactive forecast dashboard |

#### 5. MLOps & Model Management

Production-grade model lifecycle:

| Capability | Tools |
|------------|-------|
| **Model Registry** | MLflow, Weights & Biases |
| **Model Monitoring** | Evidently AI, WhyLabs |
| **Experiment Tracking** | MLflow, Neptune |

#### 6. Containerization & Deployment

Package for consistent execution anywhere:

| Deployment Target | Use Case |
|-------------------|----------|
| **Docker** | Consistent local/server execution |
| **AWS Lambda** | Serverless triggered reports |
| **Azure Functions** | Event-driven (new data → new forecast) |
| **Kubernetes** | Scalable batch processing |

### Integration Roadmap

| Phase | Focus | Effort |
|-------|-------|--------|
| **Phase 1** | Cloud database (Snowflake/BigQuery) | 1-2 weeks |
| **Phase 2** | Scheduled orchestration (Airflow/Prefect) | 1-2 weeks |
| **Phase 3** | Automated distribution (Email/Slack) | 2-3 days |
| **Phase 4** | Containerization (Docker) | 1 week |
| **Phase 5** | MLOps (MLflow tracking) | 1-2 weeks |

---

## What This Demonstrates

> "I can take a data science workflow from exploration to production — building reusable tools, not just one-time analyses."

This project shows the ability to:
- **Engineer data pipelines** — ETL from source to database
- **Build reusable software** — Custom Python packages with clean APIs
- **Automate workflows** — Reduce manual steps to zero
- **Deliver business value** — Client-ready outputs, not just notebooks

---

## Acknowledgments

Based on **DS4B 101-P: Python for Data Science Automation** by [Business Science University](https://www.business-science.io/).

## License

MIT License - feel free to use this as a template for your own automation projects.
