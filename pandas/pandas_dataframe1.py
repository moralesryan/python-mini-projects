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

## --- LOC ---
#print(df.loc["Employee 4"])

## --- ILOC ---
#print(df.iloc[1])

# --- ADDING A NEW COLUMN ---
#df["Race"] = ["Asian", "White", "French", "Latina", "White"]

# --- ADDING A NEW ROW(S) ---
new_rows = pd.DataFrame([{"Name": "Gary", "Age": 18, "Species": "Sea Snail", "Job": "Unemployed", "Hometown": "Philipines", "Salary": 0, "Has_Pet": False},
                        {"Name": "Plankton", "Age": 51, "Species": "Plankton", "Job": "Chum Bucket Owner", "Hometown": "Germany", "Salary": 1700, "Has_Pet": True}], 
                       index=["Employee 6", "Employee 7"]) #adding more dictionaries will add more rows
df = pd.concat([df, new_rows]) #concat == append but append has been discontinued

print(df)