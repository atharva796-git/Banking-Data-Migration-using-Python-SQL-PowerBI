-- Total Customers
SELECT COUNT(*) AS total_customers
FROM customer_dim;

-- Total Accounts
SELECT COUNT(*) AS total_accounts
FROM account_dim;

-- Total Transactions
SELECT COUNT(*) AS total_transactions
FROM transaction_fact;

-- Fraud Transactions
SELECT COUNT(*) AS fraud_transactions
FROM transaction_fact
WHERE fraud_flag = 1;

-- Total Transaction Amount
SELECT SUM(amount) AS total_transaction_amount
FROM transaction_fact;

-- Average Transaction Amount
SELECT AVG(amount) AS avg_transaction_amount
FROM transaction_fact;

-- Transaction Type Distribution
SELECT
    transaction_type,
    COUNT(*) AS transaction_count
FROM transaction_fact
GROUP BY transaction_type
ORDER BY transaction_count DESC;