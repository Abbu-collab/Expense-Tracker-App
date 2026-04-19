def generate_insights(df):
    avg_spend = df['amount'].mean()
    high_spend = df[df['amount'] > avg_spend]

    print("\nAverage Spending:", avg_spend)
    print("\nHigh Spending Transactions:")
    print(high_spend.head())