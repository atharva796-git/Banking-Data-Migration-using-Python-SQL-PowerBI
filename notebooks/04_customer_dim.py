import pandas as pd

customers = pd.read_csv(
    "data/raw/Telco_customer_churn.csv"
)

customer_dim = customers[
    [
        "CustomerID",
        "Gender",
        "Country",
        "State",
        "City",
        "Tenure Months",
        "Payment Method",
        "Monthly Charges",
        "Total Charges",
        "CLTV",
        "Churn Score"
    ]
].copy()

customer_dim.columns = [
    "customer_id",
    "gender",
    "country",
    "state",
    "city",
    "tenure_months",
    "payment_method",
    "monthly_charges",
    "total_charges",
    "customer_lifetime_value",
    "churn_score"
]

print(customer_dim.head())
print(customer_dim.shape)

customer_dim.to_csv(
    "data/processed/customer_dim.csv",
    index=False
)