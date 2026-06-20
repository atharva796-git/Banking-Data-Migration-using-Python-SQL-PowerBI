-- Checking if data is imported correctly
SELECT COUNT(*) AS customer_count
FROM customer_dim;

SELECT COUNT(*) AS account_count
FROM account_dim;

SELECT COUNT(*) AS transaction_count
FROM transaction_fact;

-- Checking for duplicate transactions
SELECT
    transaction_id,
    COUNT(*)
FROM transaction_fact
GROUP BY transaction_id
HAVING COUNT(*) > 1;

-- Null check
SELECT
    SUM(CASE WHEN transaction_id IS NULL THEN 1 ELSE 0 END) AS null_transaction_id,
    SUM(CASE WHEN amount IS NULL THEN 1 ELSE 0 END) AS null_amount,
    SUM(CASE WHEN source_account_id IS NULL THEN 1 ELSE 0 END) AS null_source_account
FROM transaction_fact;

-- Fraud analysis
SELECT
    fraud_flag,
    COUNT(*) AS transactions
FROM transaction_fact
GROUP BY fraud_flag;

-- Referential integrity
SELECT COUNT(*)
FROM transaction_fact t
LEFT JOIN account_dim a
ON t.source_account_id = a.account_id
WHERE a.account_id IS NULL;
