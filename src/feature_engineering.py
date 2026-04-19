def add_features(df):
    df['month'] = df['date'].dt.month
    return df