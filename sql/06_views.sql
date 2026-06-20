--Fraud Summary
CREATE OR REPLACE VIEW vw_fraud_summary AS
SELECT
    fraud_flag,
    COUNT(*) AS transaction_count,
    SUM(amount) AS total_amount
FROM transaction_fact
GROUP BY fraud_flag;

-- Transaction Type Summary
CREATE OR REPLACE VIEW vw_transaction_type_summary AS
SELECT
    transaction_type,
    COUNT(*) AS transaction_count,
    SUM(amount) AS total_amount
FROM transaction_fact
GROUP BY transaction_type;

-- Account Distribution
CREATE OR REPLACE VIEW vw_account_distribution AS
SELECT
    account_type,
    COUNT(*) AS total_accounts
FROM account_dim
GROUP BY account_type;

-- Customer Segmentation
CREATE OR REPLACE VIEW vw_customer_segments AS
SELECT
    CASE
        WHEN customer_lifetime_value < 3000 THEN 'Low Value'
        WHEN customer_lifetime_value < 5000 THEN 'Medium Value'
        ELSE 'High Value'
    END AS customer_segment,
    COUNT(*) AS total_customers
FROM customer_dim
GROUP BY customer_segment;
