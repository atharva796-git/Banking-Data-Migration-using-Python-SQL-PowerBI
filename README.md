# Banking Data Migration Platform

## Project Overview

The Banking Data Migration Platform simulates a real-world banking data migration initiative where customer, account, and transaction data are migrated from legacy source systems into a centralized reporting warehouse.

The project focuses on data migration, data quality assurance, reconciliation, validation, SQL reporting, and executive analytics. It demonstrates how banking organizations can ensure data accuracy, integrity, and reporting readiness during large-scale migration programs.

---

## Business Problem

Financial institutions frequently migrate customer and transaction data from legacy systems to modern data warehouses and reporting platforms.

During migration, organizations must ensure:

* No records are lost
* No duplicate records are introduced
* Data quality standards are maintained
* Relationships between entities remain intact
* Stakeholders can validate migration success through reporting

This project simulates that process using customer and transaction datasets.

---

## Objectives

* Build a dimensional banking data model
* Simulate customer-account relationships
* Create a transaction fact table
* Perform migration validation and reconciliation
* Load transformed data into PostgreSQL
* Develop SQL-based reporting views
* Build executive dashboards in Power BI

---

## Technology Stack

### Programming & Analytics

* Python
* Pandas

### Database

* PostgreSQL
* SQL

### Reporting

* Power BI

---

## Source Datasets

### Customer Dataset

IBM Customer Churn Dataset

Used to simulate:

* Customer Master Data
* Customer Demographics
* Customer Lifetime Value
* Payment Information

Records:

```text
7,043 Customers
```

---

### Transaction Dataset

PaySim Financial Transactions Dataset

Used to simulate:

* Banking Transactions
* Transaction Types
* Fraud Detection
* Transaction Amounts

Records:

```text
6.3 Million Transactions
```

A representative sample of:

```text
500,000 Transactions
```

was used for the final migration warehouse.

---

## Data Model

### CUSTOMER_DIM

Stores customer master information.

Key attributes:

* Customer ID
* Gender
* Country
* City
* Tenure
* Payment Method
* Customer Lifetime Value
* Churn Score

---

### ACCOUNT_DIM

Simulates banking account ownership.

Account Types:

* Savings
* Checking
* Credit

Generated Accounts:

```text
10,588 Accounts
```

---

### TRANSACTION_FACT

Stores transactional activity.

Key attributes:

* Transaction ID
* Transaction Type
* Transaction Amount
* Fraud Indicator
* Source Account
* Destination Account

Records:

```text
500,000 Transactions
```

---

## Final Warehouse Structure

```text
CUSTOMER_DIM
      |
      |
ACCOUNT_DIM
      |
      |
TRANSACTION_FACT
```

---

## Data Migration Process

### Step 1: Data Profiling

Performed exploratory analysis on source datasets.

Validated:

* Row counts
* Column structures
* Data distributions
* Fraud statistics

---

### Step 2: Customer Master Creation

Transformed customer source data into a curated dimension table.

Created:

```text
customer_dim.csv
```

---

### Step 3: Account Master Generation

Generated realistic banking account relationships.

Created:

```text
account_dim.csv
```

Supporting:

* One-to-many customer-account relationships
* Multiple account ownership scenarios

---

### Step 4: Transaction Fact Creation

Mapped transaction behavior into a banking transaction model.

Preserved:

* Transaction Type
* Transaction Amount
* Fraud Indicators

Generated:

```text
transaction_fact.csv
```

---

### Step 5: Data Quality Validation

Implemented validation controls for migration readiness.

Checks included:

* Duplicate Detection
* Null Validation
* Fraud Reconciliation
* Referential Integrity Validation
* Row Count Reconciliation

---

### Step 6: PostgreSQL Migration

Loaded all transformed datasets into PostgreSQL.

Created tables:

```sql
customer_dim
account_dim
transaction_fact
migration_audit
```

---

### Step 7: Reporting Views

Created SQL reporting views.

Views:

```sql
vw_fraud_summary
vw_transaction_type_summary
vw_account_distribution
vw_customer_segments
```

---

### Step 8: Power BI Dashboard

Built executive reporting dashboards.

Pages:

1. Migration Overview
2. Data Quality Dashboard
3. Customer Analytics
4. Transaction Analytics

---

## Migration Validation Results

| Validation Check               | Result |
| ------------------------------ | ------ |
| Duplicate Records              | 0      |
| Null Values                    | 0      |
| Invalid Accounts               | 0      |
| Referential Integrity Failures | 0      |
| Migration Status               | PASS   |

---

## Key Metrics

| Metric             |   Value |
| ------------------ | ------: |
| Customers          |   7,043 |
| Accounts           |  10,588 |
| Transactions       | 500,000 |
| Fraud Transactions |     647 |

---

## SQL Components

### Table Creation

```text
01_create_tables.sql
```

### Validation Queries

```text
02_validation_queries.sql
```

### Business Queries

```text
03_business_queries.sql
```

### Audit Table

```text
04_audit_table.sql
```

### KPI Queries

```text
05_kpi_queries.sql
```

### Reporting Views

```text
06_views.sql
```

---

## Dashboard Screenshots

### Migration Overview

(Add Screenshot)

### Data Quality Dashboard

(Add Screenshot)

### Customer Analytics

(Add Screenshot)

### Transaction Analytics

(Add Screenshot)

---

## Key Outcomes

* Successfully migrated and validated 500K+ banking transaction records
* Built a centralized PostgreSQL reporting warehouse
* Achieved zero duplicate records and zero referential integrity failures
* Automated migration validation and reconciliation checks
* Delivered executive reporting through Power BI dashboards

---

## Lessons Learned

### Data Quality Is More Important Than Data Volume

Large datasets are only valuable when data quality standards are enforced.

---

### Source Systems Rarely Align Perfectly

The customer dataset and transaction dataset had different structures and identifiers. Additional modeling and transformation were required to create a realistic banking warehouse.

---

### Validation Is Critical During Migration

Migration success depends on:

* Reconciliation
* Duplicate Detection
* Null Validation
* Referential Integrity

rather than simply moving data from one system to another.

---

### Dimensional Modeling Improves Reporting

Separating data into:

* Customer Dimension
* Account Dimension
* Transaction Fact

simplifies analytics and reporting.

---

### SQL Views Simplify Dashboard Development

Creating reporting views in PostgreSQL reduced complexity in Power BI and improved maintainability.

---

## Future Enhancements

* Snowflake Data Warehouse Integration
* AWS S3 Data Lake Storage
* Automated ETL Pipelines
* Incremental Data Loads
* Real-Time Transaction Monitoring
* Fraud Detection Modeling
* CI/CD Deployment for Data Pipelines

---

## Author

Atharva Shinde

Data Analytics | Business Analytics | Reporting & Insights
