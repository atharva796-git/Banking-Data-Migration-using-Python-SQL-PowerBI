import pandas as pd
import random

customers = pd.read_csv(
    "data/raw/Telco_customer_churn.csv"
)

accounts = []

account_counter = 1

for customer in customers["CustomerID"]:

    num_accounts = random.choices(
        [1, 2, 3],
        weights=[60, 30, 10]
    )[0]

    account_types = random.sample(
        ["Savings", "Checking", "Credit"],
        k=num_accounts
    )

    for acc_type in account_types:

        accounts.append({
            "account_id": f"ACC{account_counter:06d}",
            "customer_id": customer,
            "account_type": acc_type,
            "account_status": "Active"
        })

        account_counter += 1

accounts_df = pd.DataFrame(accounts)

print(accounts_df.head())

print("\nTotal Accounts:")
print(len(accounts_df))

accounts_df.to_csv(
    "data/processed/accounts.csv",
    index=False
)