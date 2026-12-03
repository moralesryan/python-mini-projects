import pandas as pd 

df = pd.read_json("pandas/pokemons.json")

print(df.to_string())