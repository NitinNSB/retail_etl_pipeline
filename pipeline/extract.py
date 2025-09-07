import pandas as pd

def extract(file_path = "./data/raw/online_retail.csv"):
    if file_path.endswith(".csv"):
        df = pd.read_csv(file_path)
    elif file_path.endswith(".xlsx"):
        df = pd.read_excel(file_path)
    else:
        raise ValueError("Unsupported file type")
    print(f"Extracted {len(df)} rows from {file_path}")
    return df
