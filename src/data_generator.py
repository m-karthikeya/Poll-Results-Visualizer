#data generator
import pandas as pd
import numpy as np

def generate_data(n=500):
    np.random.seed(42)

    data = pd.DataFrame({
        "Respondent_ID": range(1, n+1),
        "Region": np.random.choice(["North", "South", "East", "West"], n),
        "Age_Group": np.random.choice(["18-25", "26-35", "36-50", "50+"], n),
        "Question": "Favorite Product",
        "Option_Selected": np.random.choice(
            ["Product A", "Product B", "Product C"],
            n,
            p=[0.33, 0.34, 0.33]
        ),
        "Date": pd.date_range(start="2024-01-01", periods=n, freq="D")
    })

    return data