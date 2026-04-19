#data cleaning
def clean_data(df):
    df = df.copy()

    df.dropna(inplace=True)

    df["Region"] = df["Region"].str.strip()
    df["Option_Selected"] = df["Option_Selected"].str.strip()

    return df