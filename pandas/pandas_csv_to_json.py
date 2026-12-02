import pandas as pd

#HOW TO CONVERT X FILE INTO X TYPE OF FILE
df = pd.read_csv("pandas/pokemons.csv")
df.to_json("pokemons.csv", orient="records", indent=4, force_ascii=False)