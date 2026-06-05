def validate_data(df):

    assert df["order_id"].isnull().sum() == 0

    assert (df["quantity"] > 0).all()

    assert (df["price"] > 0 ).all()

    print("All quality checks passed")

    
   
