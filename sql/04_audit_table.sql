CREATE TABLE migration_audit (
    audit_id SERIAL PRIMARY KEY,
    batch_name VARCHAR(100),
    source_records INT,
    target_records INT,
    duplicate_records INT,
    validation_status VARCHAR(20),
    load_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO migration_audit (
    batch_name,
    source_records,
    target_records,
    duplicate_records,
    validation_status
)
VALUES (
    'Transaction Migration',
    500000,
    500000,
    0,
    'PASS'
);

SELECT * FROM migration_audit;