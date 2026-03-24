# Read Me First

## Introduction

This project contains the schema and data for a mock database.
The database represents a front-of-house/back-of-house processing system:
  * Transactional Fact Tables: `invoice`: Invoice Processing, `payment`: Payment Processing
  * Reconciliation: Relations in snowflake schema with Invoices and Payments at the center.
    * Invoice and Payment Detail records are deleted on cascade when parent record is deleted.
    * Line items can be soft deleted by updating a `invoice_detail.deleted` or `payment_detail.deleted` field with a value of 'Y' or 'N', assuming a simple char datatype.

## Setup and Configuration

* **database_name:** Name of the database to connect to (defaults to 'powerbi')
* **connection_string:** Custom connection string for psql (optional)
  * **Format:** 'postgresql://user:password@host:port/database'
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
