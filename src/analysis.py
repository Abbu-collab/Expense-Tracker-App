def analyze_data(df):
    category_spend = df.groupby('category')['amount'].sum()
    monthly_spend = df.groupby('month')['amount'].sum()

    return category_spend, monthly_spend