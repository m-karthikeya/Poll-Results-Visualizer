#analysis
import pandas as pd

def overall_analysis(df):
    counts = df["Option_Selected"].value_counts()
    percentages = df["Option_Selected"].value_counts(normalize=True) * 100

    return pd.DataFrame({
        "Count": counts,
        "Percentage": percentages.round(2)
    })


def region_analysis(df):
    return pd.crosstab(
        df["Region"],
        df["Option_Selected"],
        normalize="index"
    ) * 100


def age_analysis(df):
    return pd.crosstab(
        df["Age_Group"],
        df["Option_Selected"],
        normalize="index"
    ) * 100