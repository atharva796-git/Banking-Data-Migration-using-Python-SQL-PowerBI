-- Account Distribution
SELECT
    account_type,
    COUNT(*) AS total_accounts
FROM account_dim
GROUP BY account_type
ORDER BY total_accounts DESC;

-- Customers Value Segmentation
SELECT
    CASE
        WHEN customer_lifetime_value < 3000 THEN 'Low Value'
        WHEN customer_lifetime_value < 5000 THEN 'Medium Value'
        ELSE 'High Value'
    END AS customer_segment,
    COUNT(*) AS customers
FROM customer_dim
GROUP BY customer_segment;

-- Top 10 Transactions
SELECT
    transaction_id,
    amount,
    transaction_type
FROM transaction_fact
ORDER BY amount DESC
LIMIT 10;

-- Total Fraud Amount
SELECT
    fraud_flag,
    SUM(amount) AS total_amount
FROM transaction_fact
GROUP BY fraud_flag;