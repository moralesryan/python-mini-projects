import pandas as pd

df = pd.read_csv("pandas/pokemons.csv")

# --- RETRIEVING THE FIRST AND LAST 5 ROWS OF A SPECIFIC COLUMN ---
#print(df["Name"])

# --- RETRIEVING THE WHOLE COLUMN OF A SPECIFIC DATASET ---
#print(df["Height"].to_string())

# --- RETRIEVING DIFFERENT COLUIMNS FROM THE DATASET ---
print(df[["Name", "Height", "Weight"]].to_string())