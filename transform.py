import pandas as pd

def transform_data(record):
    df = pd.DataFrame([record])

    if df["price_usd"].iloc[0] <= 0:
        raise ValueError("Invalid BTC price")

    df["price_usd"] = df["price_usd"].round(2)

    print("Transformed:")
    print(df)
    return df
