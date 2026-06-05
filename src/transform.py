
import pandas as pd 

def transform_data(df):
    df = df.drop_duplicates()

    df["order_date"] = pd.to_datetime(df["order_date"])

    df["sales_amount"] = df["quantity"] * df["price"]

    df.to_csv(
        "data/processed/processed_sales.csv",
        index=False
    )

    return df 