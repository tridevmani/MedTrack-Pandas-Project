import pandas as pd

def analyze_data(inventory, sales):

    # Merge datasets
    df = pd.merge(inventory, sales, on="medicine")

    # Revenue calculation
    df["revenue"] = df["units_sold"] * df["price"]

    # Groupby summary
    summary = sales.groupby("medicine")["units_sold"].sum().reset_index()

    # Pivot table
    pivot = pd.pivot_table(
        sales,
        values="units_sold",
        index="date",
        columns="medicine",
        aggfunc="sum"
    )

    return df, summary, pivot