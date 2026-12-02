import pandas as pd

studentId = [100, 102, 104, 200, 202]

series = pd.Series(studentId, index=["a", "b", "c", "d", "e"])

# ***** LOC ***** (Location)

## --- HOW TO ACCESS A VALUE ---
#series.loc["a"] = 250
#print(series)

## --- HOW TO RETURN ONE SPECIFIC VALUE ---
#this will return the value from a specific key
#print(series.loc["a"])

# ***** ILOC ***** (Integer Location)
#this will return the value from a specific integer/index
#print(series.iloc[0]) 

#Sorting data
print(series[series < 200])