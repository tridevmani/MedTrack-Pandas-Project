import matplotlib.pyplot as plt

def plot_sales(summary):
    plt.figure()

    plt.bar(summary["medicine"], summary["units_sold"])
    plt.title("Total Sales per Medicine")
    plt.xlabel("Medicine")
    plt.ylabel("Units Sold")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("output/sales_bar_chart.png")
    plt.close()


def plot_revenue(analysis_df):
    plt.figure()

    top_data = analysis_df.head(10)

    plt.bar(top_data["medicine"], top_data["revenue"])
    plt.title("Top Revenue Medicines")
    plt.xlabel("Medicine")
    plt.ylabel("Revenue")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("output/revenue_chart.png")
    plt.close()
    
    
    