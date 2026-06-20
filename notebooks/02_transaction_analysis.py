import pandas as pd

transactions = pd.read_csv(
    "data/raw/PS_20174392719_1491204439457_log.csv"
)

print("Rows:", len(transactions))

print("\nTransaction Types")
print(transactions["type"].value_counts())

print("\nUnique Source Accounts")
print(transactions["nameOrig"].nunique())

print("\nUnique Destination Accounts")
print(transactions["nameDest"].nunique())

print("\nFraud Transactions")
print(transactions["isFraud"].sum())

# These values reveal that we can't A real bank would never have:
# 7,043 customers → 9 million+ accounts. So we cannot directly use PaySim account IDs as our banking accounts.
# Therefore, we are going to create our own sort of "Bank Account Master". (Customers → Accounts → Transactions)
# We have 7,043 customers, so we'll roughly create 12,000 - 15,000 accounts.