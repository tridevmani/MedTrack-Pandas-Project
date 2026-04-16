import pandas as pd

def generate_alerts(df):

    today = pd.Timestamp.today()

    # Expiry check
    df["days_left"] = (df["expiry_date"] - today).dt.days

    df["expiry_status"] = df["days_left"].apply(
        lambda x: "Expired" if x < 0 else ("Expiring Soon" if x < 7 else "Safe")
    )

    # Stock check
    df["stock_status"] = df["quantity"].apply(
        lambda x: "Low Stock" if x < 10 else "Sufficient"
    )

    return df