-- Account dim table
CREATE TABLE account_dim (
    account_id VARCHAR(20) PRIMARY KEY,
    customer_id VARCHAR(20) NOT NULL,
    account_type VARCHAR(20),
    account_status VARCHAR(20),

    CONSTRAINT fk_account_customer
        FOREIGN KEY (customer_id)
        REFERENCES customer_dim(customer_id)
);

-- Transactions fact table
CREATE TABLE transaction_fact (
    transaction_id VARCHAR(20) PRIMARY KEY,
    transaction_day INT,
    transaction_type VARCHAR(20),
    amount NUMERIC(18,2),
    fraud_flag INT,
    source_account_id VARCHAR(20),
    destination_account_id VARCHAR(20),

    CONSTRAINT fk_source_account
        FOREIGN KEY (source_account_id)
        REFERENCES account_dim(account_id),

    CONSTRAINT fk_destination_account
        FOREIGN KEY (destination_account_id)
        REFERENCES account_dim(account_id)
);