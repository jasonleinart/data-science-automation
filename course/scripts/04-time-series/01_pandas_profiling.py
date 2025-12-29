# DS4B 101-P: PYTHON FOR DATA SCIENCE AUTOMATION ----
# Module 4 (Time Series): Profiling Data ----

# COMPATIBILITY NOTE:
# - pandas_profiling has been renamed to ydata_profiling
# - ydata_profiling 4.5.x works with pandas 1.5.x
# - ydata_profiling 4.10+ requires pandas 2.0+
# - If you get errors, check: pip install ydata-profiling==4.5.1

# IMPORTS

import pandas as pd

from ydata_profiling import ProfileReport
import ydata_profiling  # Enables df.profile_report() extension

from my_pandas_extensions.database import collect_data

df = collect_data()
df


# PANDAS PROFILING

# Get a Profile

profile = ProfileReport(
    df = df
)

profile


# Sampling - Big Datasets

df.profile_report()

df.sample(frac=0.5).profile_report()

# Note: dark_mode parameter was removed in ydata_profiling v4.x
# For dark mode, use HTML/CSS customization or view in dark-mode browser
# df.profile_report(dark_mode = True)  # No longer supported


# Pandas Helper
# ?pd.DataFrame.profile_report


# Saving Output
# Note: Save to the course/scripts/04-time-series folder
# Run from project root: python course/scripts/04-time-series/01_pandas_profiling.py

df.profile_report().to_file("course/scripts/04-time-series/profile_report.html")


# VSCode Extension - Browser Preview



