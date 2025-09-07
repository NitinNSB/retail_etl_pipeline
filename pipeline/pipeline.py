from extract import extract
from transform import transform
from load import load
import pandas as pd


def main():
    print("Starting ETL pipeline...")

    # Step 1: Extract
    raw_df = extract()
    print("Extract step completed.")

    # Step 2: Transform
    customers_df, products_df, sales_df = transform(raw_df)
    print("Transform step completed.")

    # Step 3: Load
    load(customers_df, products_df, sales_df)
    print("Load step completed.")

    print("ETL pipeline finished successfully!")
