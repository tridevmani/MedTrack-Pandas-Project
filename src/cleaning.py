import pandas as pd

def clean_inventory(df):
    df = df.drop_duplicates()
    df.fillna(0, inplace=True)
    df["expiry_date"] = pd.to_datetime(df["expiry_date"])
    return df


def clean_sales(df):
    df = df.drop_duplicates()
    df.fillna(0, inplace=True)
    df["date"] = pd.to_datetime(df["date"])
    return df