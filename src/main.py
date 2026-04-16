import pandas as pd
from cleaning import clean_inventory, clean_sales
from analysis import analyze_data
from alerts import generate_alerts
from visualization import plot_sales, plot_revenue

# STEP 1: Load data
inventory = pd.read_csv("data/inventory.csv")
sales = pd.read_csv("data/sales.csv")

# STEP 2: Clean data
inventory = clean_inventory(inventory)
sales = clean_sales(sales)

# STEP 3: Analysis
analysis_df, summary, pivot = analyze_data(inventory, sales)

# STEP 4: Alerts
inventory = generate_alerts(inventory)

# STEP 5: Save outputs
analysis_df.to_csv("output/analysis_report.csv", index=False)
summary.to_csv("output/sales_summary.csv", index=False)
pivot.to_csv("output/pivot_table.csv")
inventory.to_csv("output/inventory_alerts.csv", index=False)

print("✅ MedTrack Project Completed Successfully!")
plot_sales(summary)
plot_revenue(analysis_df)