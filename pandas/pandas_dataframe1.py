import pandas as pd

data = {
    "Name": ["Spongebob", "Patrick", "Squidward", "Sandy", "Mr Krabs"],
    "Age": [30, 35, 50, 24, 65],
    "Species": ["Sea Sponge", "Starfish", "Octopus", "Squirrel", "Crab"],
    "Job": ["Fry Cook", "Unemployed", "Cashier", "Scientist", "Restaurant Owner"],
    "Hometown": ["Bikini Bottom", "Bikini Bottom", "Bikini Bottom", "Texas", "Bikini Bottom"],
    "Salary": [350, 0, 420, 900, 5000],
    "Has_Pet": [True, False, False, False, False]
}

df = pd.DataFrame(data, index=["Employee 1", "Employee 2", "Employee 3", "Employee 4", "Employee 5"])

print(df.loc["Employee 4"])