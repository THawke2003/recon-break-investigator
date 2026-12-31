import pandas as pd
import numpy as np
trades = pd.read_csv("trades.csv")
broker = pd.read_csv("broker.csv")

recon = pd.merge(trades, broker, on = "trade_id", how = "outer",
suffixes = ("_ours","_broker"), indicator = True)

#on="trade_id" pairs each of our trades with the broker's trade that has the same ID.
#how="outer" keeps trades even when one side doesn't have them, so T004 isn't dropped.
#suffixes labels the columns, e.g. quantity_ours and quantity_broker.
#indicator=True adds a _merge column showing whether each trade was found in both files or only one.

recon["qty_difference"] = recon["quantity_ours"] - recon["quantity_broker"]
recon["price_difference"] = recon["price_ours"] - recon["price_broker"]

conditions = [
    recon["_merge"] != "both",
    recon["qty_difference"] != 0,
    recon["price_difference"].abs() > 0.001,
]
labels = ["missing", "quantity", "price"]

recon["break_type"] = np.select(conditions, labels, default="matched")



# creates new column showing price and quantity differences

breaks = recon[
    (recon["_merge"] != "both")
    | (recon["qty_difference"] != 0)
    | (recon["price_difference"].abs() > 0.001)
]

#!= - does not equal
#| or

print(breaks[["trade_id", "_merge", "qty_difference", "price_difference","break_type"]])

#print(recon)