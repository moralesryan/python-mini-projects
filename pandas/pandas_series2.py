import pandas as pd

calories = {
    "Day 1": 1750,
    "Day 2": 2100, 
    "Day 3": 1500
}

series = pd.Series(calories)

# --- Modifying an index/key ---
series.loc["Day 2"] += 500

# --- Accesing an index/key ---
print(series[series >= 2000])

