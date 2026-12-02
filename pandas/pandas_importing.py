import pandas as pd

df = pd.read_csv("pandas/pokemons.csv")

#print(df) # this will only print the first and last 5 rows of the dataset

print(df.to_string()) # this will print the whole dataset 

