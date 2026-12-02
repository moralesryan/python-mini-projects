import pandas as pd

df = pd.read_csv("pandas/pokemons.csv")
df.to_json("pokemons.csv", orient="records", indent=4, force_ascii=False)