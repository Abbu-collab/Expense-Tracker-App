import pandas as pd   # ✅ ADD THIS LINE

def clean_data(df):
    df.dropna(inplace=True)
    df['date'] = pd.to_datetime(df['date'])
    return df