import pandas as pd
import glob 

def extract_data():
    files = glob.glob("data/raw/*.csv")

    df_list = []

    for file in files :
        df = pd.read_csv(file)
        df_list.append(df)
        
    return pd.concat(df_list , ignore_index=True)