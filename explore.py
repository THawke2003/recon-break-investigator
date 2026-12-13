import pandas as pd  # pyright: ignore[reportMissingModuleSource]
import numpy as np  # pyright: ignore[reportMissingModuleSource]
trades = pd.read_csv('trades.csv')
#reads the trades.csv file and stores it in a pandas DataFrame called trades
print(trades)
#prints the contents of the trades DataFrame to the console
print(trades[trades["side"] == "BUY"])
#prints the columns that are equal to "BUY" in the "side" column of the trades DataFrame

trades["signed quantity"] = np.where(trades["side"] == "BUY", trades["quantity"], -trades["quantity"])
#creates a new column called "signed quantity" in the trades DataFrame, where the value is equal to the "quantity" column if 
# the "side" column is equal to "BUY", and equal to the negative of the "quantity" column if the "side" column is equal to "SELL"

print(trades.groupby("instrument")["signed quantity"].sum())
#prints the sum of the "quantity" column for each unique value in the "instrument" column of the trades DataFrame
