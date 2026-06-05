def generate_report(df):
    print("\n===== KPI REPORT =====")
    print("Total Revenue:", df["sales_amount"].sum())
    print("\nRevenue By Category")

    print(
        df.groupby("category")["sales_amount"].sum()
    )

    print(
        df.groupby("product")["sales_amount"].sum().sort_values(ascending=False)
    )


