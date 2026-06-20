import pandas as pd

accounts = pd.read_csv("data/processed/accounts.csv")
transaction_fact = pd.read_csv("data/processed/transaction_fact.csv")

# 1. Duplicate Transactions
duplicates = transaction_fact.duplicated(
    subset=["transaction_id"]
).sum()
print("Duplicate Transactions:", duplicates)

# 2. Null Values
print("\nNull Values:")
print(transaction_fact.isnull().sum())

# 3. Fraud Summary
print("\nFraud Summary:")
print(transaction_fact["fraud_flag"].value_counts())

# 4. Transaction Types
print("\nTransaction Type Distribution:")
print(transaction_fact["transaction_type"].value_counts())

# 5. Referential Integrity
valid_accounts = set(accounts["account_id"])

invalid_source = (
    ~transaction_fact["source_account_id"]
    .isin(valid_accounts)
).sum()

invalid_destination = (
    ~transaction_fact["destination_account_id"]
    .isin(valid_accounts)
).sum()

print("\nInvalid Source Accounts:", invalid_source)
print("Invalid Destination Accounts:", invalid_destination)