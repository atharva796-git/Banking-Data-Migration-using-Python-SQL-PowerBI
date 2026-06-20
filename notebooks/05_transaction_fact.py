import pandas as pd
import numpy as np

accounts = pd.read_csv(
    "data/processed/accounts.csv"
)

transactions = pd.read_csv(
    "data/raw/PS_20174392719_1491204439457_log.csv"
)

transactions = transactions.sample(
    n=500000,
    random_state=42
)

print("Accounts:", accounts.shape)
print("Transactions:", transactions.shape)

transactions = transactions.reset_index(drop=True)

transactions["transaction_id"] = [
    f"TXN{i:08d}"
    for i in range(1, len(transactions) + 1)
]

account_ids = accounts["account_id"].tolist()

transactions["source_account_id"] = np.random.choice(
    account_ids,
    size=len(transactions)
)

transactions["destination_account_id"] = np.random.choice(
    account_ids,
    size=len(transactions)
)

transaction_fact = transactions[
    [
        "transaction_id",
        "step",
        "type",
        "amount",
        "isFraud",
        "source_account_id",
        "destination_account_id"
    ]
].copy()

transaction_fact.columns = [
    "transaction_id",
    "transaction_day",
    "transaction_type",
    "amount",
    "fraud_flag",
    "source_account_id",
    "destination_account_id"
]

print(transaction_fact.head())

print("\nShape:")
print(transaction_fact.shape)

# transaction_fact.to_csv(
#     "data/processed/transaction_fact.csv",
#     index=False
# )

same_accounts = (
    transaction_fact["source_account_id"]
    ==
    transaction_fact["destination_account_id"]
).sum()

print("Same Account Transactions:", same_accounts)