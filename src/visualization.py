import matplotlib.pyplot as plt
import os

def visualize_data(category_spend, monthly_spend):

    if not os.path.exists("outputs"):
        os.makedirs("outputs")

    # Pie Chart
    plt.figure()
    category_spend.plot(kind='pie', autopct='%1.1f%%')
    plt.title("Category-wise Spending")
    plt.savefig("outputs/pie_chart.png")

    # Bar Chart
    plt.figure()
    category_spend.plot(kind='bar')
    plt.title("Category Spending")
    plt.savefig("outputs/bar_chart.png")

    # Line Chart
    plt.figure()
    monthly_spend.plot(kind='line')
    plt.title("Monthly Spending Trend")
    plt.savefig("outputs/line_chart.png")

    print("Charts saved in outputs folder!")