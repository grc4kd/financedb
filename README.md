# Usage Instructions
This document provides instructions for using the powerbiclone application, including how to interact with the database models and run the data processing scripts.

## Database Models
The powerbiclone application uses SQLAlchemy ORM models to represent financial data. The main models are:

1. Account - Represents financial accounts with identifiers, names, types, and status
2. Invoice - Represents invoice header information and links to accounts
3. InvoiceDetail - Represents line item details for invoices
4. Payment - Represents payment header information and links to accounts
5. PaymentDetail - Represents how payments are applied to invoices
6. PurchaseOrder - Represents purchase order header information and links to vendors
7. PurchaseOrderDetail - Represents line item details for purchase orders

Each model follows consistent naming conventions: 
 - Table names use lowercase singular form (e.g., “account”, “invoice”)
 - Detail tables use lowercase plural with ‘details’ suffix (e.g., “invoicedetails”, “paymentdetails”)
 - All tables use the dbo schema

## Database Configuration

The application supports both PostgreSQL and MSSQL database connections. Database connection parameters are configured through environment variables:

1. DB_USER - Database username
1. DB_PASSWORD - Database password
1. DB_HOST - Database host (default: localhost)
1. DB_PORT - Database port (default: 1433 for MSSQL)
1. DB_NAME - Database name (default: financedb)
1. DB_TYPE - Database type (default: mssql)

To connect to the database, use the `database_config.get_database_url()` function which returns a properly formatted SQLAlchemy URL.

## Data Loading Scripts
The application includes data loading scripts for seeding and processing data:

- seed_database.py - Seeds the database with sample financial data
- load_records.py - Loads records from external sources

## Example Usage
Basic usage for loading sample data:

```python3 seed_database.py
"""Database connection examples:"""
from database_config import get_database_url
from sqlalchemy import create_engine

# Get database URL
db_url = get_database_url()

# Create engine
engine = create_engine(db_url)

# Use engine to query the database
with engine.connect() as conn:
    result = conn.execute("SELECT * FROM account")
    for row in result:
        print(row)
```

## For the shell prototype project in [`sql/`](sql/):

This project contains the schema and data for a mock database.

The database represents a front-of-house/back-of-house processing system:
  - Transactional Fact Tables: `invoice`: Invoice Processing, `payment`: Payment Processing
  - Reconciliation: Relations in snowflake schema with Invoices and Payments at the center.
    - Invoice and Payment Detail records are deleted on cascade when parent record is deleted.
    - Line items can be soft deleted by updating a `invoice_detail.deleted` or `payment_detail.deleted` field with a value of 'Y' or 'N', assuming a simple char datatype.

## Setup and Configuration

- **database_name:** Name of the database to connect to (defaults to 'powerbi')
- **connection_string:** Custom connection string for psql (optional)
  - **Format:** 'postgresql://user:password@host:port/database'
  If not provided, environment variables will be used

To connect to a Postgresql database and load from environment (shell variables):

```bash
# set env vars first (manually set for demonstration in interactive shell session)
# use your own variables or load config into env in production scripts (secrets/sensitive data)
export PGHOST=172.17.0.3
export PGUSER=postgres
export PGPASSWORD=mysecretpassword ##  NOTE: Do not use this password in production

./insert_sample_data.sh [database_name] [connection_string]
```
