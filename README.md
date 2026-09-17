# DS4B 101-P: Python for Data Science Automation

Completed coursework from [Business Science University](https://www.business-science.io/) **DS4B 101-P**. It is a teaching archive, not a production reporting system.

The course builds one pipeline on a bike-sales sample:

```
Excel → SQLite → pandas accessors → AutoARIMA (sktime) → Papermill notebooks
```

This is not a production reporting system and is not the stack used for client work.

## What is in the tree

| Path | Role |
|------|------|
| `course/notebooks/` | Ten teaching modules (`nb01`…), plus two challenges with solutions |
| `course/scripts/` | Module scripts, including the report runner in `10-jupyter-html-pdf/` |
| `my_pandas_extensions/` | Course package: collect, summarize-by-time, ARIMA, plot, Papermill `run_reports()` |
| `data/` | Sample Excel files and `bike_orders_database.sqlite` |
| `docs/` | Course PDFs from BSU |
| `environment.yml` | Historical course pins (Python 3.7-era). The original conda env is not assumed to exist. |

Generated HTML/PDF report folders are empty. Parameterized `.ipynb` outputs are local-only (gitignored). There is no one-command CLI.

## Package sketch

After `collect_data()`, column names use underscores (`order_date`, `total_price`).

```python
from my_pandas_extensions.database import collect_data
from my_pandas_extensions.timeseries import summarize_by_time
from my_pandas_extensions.forecasting import arima_forecast

df = collect_data()

forecast_df = (
    df.summarize_by_time(
        date_column="order_date",
        value_column="total_price",
        rule="M",
    ).arima_forecast(h=12, sp=12)
)
```

`run_reports()` (Papermill + nbconvert) is in `my_pandas_extensions/reporting.py`. Use it from a matching environment; this README does not claim HTML/PDF artifacts are checked in.

## Skills this course exercised

pandas, SQLAlchemy, SQLite, sktime AutoARIMA, plotnine, Papermill, nbconvert, pandas-flavor method chaining.

## License

Coursework derived from BSU DS4B 101-P. Do not treat this repository as a redistributable template or as MIT-licensed BSU material.
