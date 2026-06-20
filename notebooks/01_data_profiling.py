import os

print("STARTING SCRIPT")
print("Current Directory:", os.getcwd())

import pandas as pd

customers = pd.read_csv("data/raw/Telco_customer_churn.csv")
print("Customers loaded")

transactions = pd.read_csv("data/raw/PS_20174392719_1491204439457_log.csv")
print("Transactions loaded")

print("CUSTOMERS:", customers.shape)
print("TRANSACTIONS:", transactions.shape)

print("SCRIPT FINISHED")

print("\nCUSTOMER COLUMNS")
print(customers.columns.tolist())

print("\nTRANSACTION COLUMNS")
print(transactions.columns.tolist())