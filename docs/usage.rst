Usage Instructions
==================

This document provides instructions for using the powerbiclone application, including how to
interact with the database models and run the data processing scripts.

Database Models
---------------

The powerbiclone application uses SQLAlchemy ORM models to represent financial data. The main models are:

1. **Account** - Represents financial accounts with identifiers, names, types, and status
2. **Invoice** - Represents invoice header information and links to accounts
3. **InvoiceDetail** - Represents line item details for invoices
4. **Payment** - Represents payment header information and links to accounts
5. **PaymentDetail** - Represents how payments are applied to invoices
6. **PurchaseOrder** - Represents purchase order header information and links to vendors
7. **PurchaseOrderDetail** - Represents line item details for purchase orders

Each model follows consistent naming conventions:
- Table names use lowercase singular form (e.g., "account", "invoice")
- Detail tables use lowercase plural with 'details' suffix (e.g., "invoicedetails", "paymentdetails")
- All tables use the dbo schema

Database Configuration
----------------------

The application supports both PostgreSQL and MSSQL database connections. Database connection parameters are configured through environment variables:

- ``DB_USER`` - Database username
- ``DB_PASSWORD`` - Database password
- ``DB_HOST`` - Database host (default: localhost)
- ``DB_PORT`` - Database port (default: 1433 for MSSQL)
- ``DB_NAME`` - Database name (default: financedb)
- ``DB_TYPE`` - Database type (default: mssql)

To connect to the database, use the ``database_config.get_database_url()`` function which returns a properly formatted SQLAlchemy URL.

Data Loading Scripts
--------------------

The application includes data loading scripts for seeding and processing data:

1. ``seed_database.py`` - Seeds the database with sample financial data
2. ``load_records.py`` - Loads records from external sources

Example Usage
-------------

Basic usage for loading sample data:

.. code-block:: bash

   python seed_database.py

Database connection examples:

.. code-block:: python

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
