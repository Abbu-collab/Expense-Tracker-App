import pandas as pd
import numpy as np
import os

def generate_data():
    np.random.seed(42)

    categories = ['Food', 'Travel', 'Rent', 'Shopping', 'Bills', 'Entertainment']
    payment_modes = ['Cash', 'Card', 'UPI']

    data = {
        "date": pd.date_range(start="2024-01-01", periods=200),
        "category": np.random.choice(categories, 200),
        "amount": np.random.randint(100, 5000, 200),
        "payment_mode": np.random.choice(payment_modes, 200)
    }

    df = pd.DataFrame(data)

    if not os.path.exists("data"):
        os.makedirs("data")

    df.to_csv("data/expenses.csv", index=False)
    print("Dataset generated successfully!")

    return df