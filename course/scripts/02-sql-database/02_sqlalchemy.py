# DS4B 101-P: PYTHON FOR DATA SCIENCE AUTOMATION ----
# SQL DATABASES (Module 2): Working with SQLAlchemy ----

# IMPORTS ----

import pandas as pd
import sqlalchemy as sql
from sqlalchemy import text  # Required for SQLAlchemy 2.0+

import os

# Note: Database already exists at data/bike_orders_database.sqlite
# This script shows how to create one from scratch

# CREATING A DATABASE ----

# Instatiate a database (use existing path)

engine = sql.create_engine("sqlite:///data/bike_orders_database.sqlite")

conn = engine.connect()

# Read Excel Files

bikes_df = pd.read_excel("data/raw/bikes.xlsx")
bikeshops_df = pd.read_excel("data/raw/bikeshops.xlsx")
orderlines_df = pd.read_excel("data/raw/orderlines.xlsx")


# Create Tables (if_exists="replace" to handle re-runs)
bikes_df.to_sql("bikes", con=conn, if_exists="replace")

pd.read_sql(text("SELECT * FROM bikes"), con=conn)

bikeshops_df.to_sql("bikeshops", con=conn, if_exists="replace")
pd.read_sql(text("SELECT * FROM bikeshops"), con=conn)

orderlines_df \
    .iloc[: , 1:] \
    .to_sql("orderlines", con=conn, if_exists="replace")

pd.read_sql(text("SELECT * FROM orderlines"), con=conn)


# Close Connection
conn.close()

# RECONNECTING TO THE DATABASE

# Connecting is the same as creating
engine = sql.create_engine("sqlite:///data/bike_orders_database.sqlite")

conn = engine.connect()

# GETTING DATA FROM THE DATABASE

# Get the table names (SQLAlchemy 2.0 way)
inspector = sql.inspect(engine)

inspector.get_table_names()

# Read the data using text() for raw SQL
tables = inspector.get_table_names()
pd.read_sql(text(f"SELECT * FROM {tables[2]}"), con=conn)

# Close connection
conn.close()