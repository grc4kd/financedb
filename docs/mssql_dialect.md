# SQLAlchemy MS SQL Dialect Documentation

## Overview

This documentation covers using SQLAlchemy's Microsoft SQL Server dialect for Python applications. The Microsoft SQL Server dialect provides support for connecting to and working with Microsoft SQL Server databases, including special features and data types unique to SQL Server.

## Installation and Setup

### Required Python Packages

```bash
pip install sqlalchemy
pip install pyodbc  # For PyODBC dialect (recommended)
```

### Connection Examples

#### Using PyODBC (Recommended)

```python
from sqlalchemy import create_engine

# Standard connection
engine = create_engine('mssql+pyodbc://username:password@server/dbname?driver=ODBC+Driver+18+for+SQL+Server')

# With connection pooling
engine = create_engine(
    'mssql+pyodbc://username:password@server/dbname?driver=ODBC+Driver+18+for+SQL+Server',
    pool_pre_ping=True,
    pool_recycle=3600
)
```

#### Using pymssql

```python
engine = create_engine('mssql+pymssql://username:password@server/dbname')
```

#### Using mssql-python

```python
engine = create_engine('mssql+mssqlpython://username:password@server/dbname')
```

#### Using aioodbc (Async)

```python
from sqlalchemy.ext.asyncio import create_async_engine

engine = create_async_engine('mssql+aiomssql://username:password@server/dbname')
```

## Core MS SQL Features

### Auto Increment Behavior / IDENTITY Columns

SQL Server supports IDENTITY columns for auto-incrementing values:

```python
from sqlalchemy import Column, Integer, String
from sqlalchemy.dialects.mssql import IDENTITY

class MyTable(Base):
    __tablename__ = 'my_table'
    id = Column(Integer, IDENTITY(start=1, increment=1), primary_key=True)
    name = Column(String(50))
```

Controlling "Start" and "Increment":

```python
# Start at 1000, increment by 10
id = Column(Integer, IDENTITY(start=1000, increment=10), primary_key=True)
```

### Data Type Support

SQLAlchemy MS SQL dialect supports various SQL Server-specific data types:

```python
from sqlalchemy.dialects.mssql import (
    BIT, DATETIME2, DATETIMEOFFSET, IMAGE, JSON, MONEY, 
    NTEXT, REAL, ROWVERSION, SMALLDATETIME, SMALLMONEY,
    SQL_VARIANT, TIME, TIMESTAMP, TINYINT, UNIQUEIDENTIFIER, XML
)

class MyModel(Base):
    __tablename__ = 'my_model'
    id = Column(UNIQUEIDENTIFIER, primary_key=True)
    timestamp = Column(DATETIME2)
    data = Column(JSON)
    amount = Column(MONEY)
    email = Column(String(255))
    is_active = Column(BIT)
    file_data = Column(IMAGE)
    description = Column(NTEXT)
    score = Column(REAL)
    row_version = Column(ROWVERSION)
```

### Date / Time Handling

SQL Server provides several date/time data types with different precision levels:

```python
from sqlalchemy.dialects.mssql import DATETIME2, DATETIMEOFFSET, SMALLDATETIME, TIME

class Event(Base):
    __tablename__ = 'events'
    
    event_id = Column(Integer, primary_key=True)
    created_at = Column(DATETIME2)  # High precision datetime
    timezone_offset = Column(DATETIMEOFFSET)  # Datetime with timezone
    event_time = Column(TIME)  # Time only
    short_date = Column(SMALLDATETIME)  # Less precise datetime
```

### MSSQL-Specific SQL Constructs

#### try_cast() function

SQLAlchemy provides try_cast function for graceful type conversion:

```python
from sqlalchemy.dialects.mssql import try_cast
from sqlalchemy import cast, String

# This will gracefully handle conversion errors
query = session.query(try_cast(MyTable.amount, String))
```

## External Dialects Integration

### PyODBC Specific Configuration

```python
engine = create_engine(
    'mssql+pyodbc:///?odbc_connect='
    'DRIVER={ODBC Driver 18 for SQL Server};'
    'SERVER=server_name;'
    'DATABASE=database_name;'
    'UID=username;'
    'PWD=password;'
    'MARS_Connection=Yes;'  # Required for some operations
)
```

### Azure SQL Considerations

For Azure SQL Database and Synapse Analytics:

```python
# Avoiding transaction-related exceptions
from sqlalchemy import event
from sqlalchemy.pool import Pool

@event.listens_for(Pool, "connect")
def set_sqlite_pragma(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("SET IMPLICIT_TRANSACTIONS OFF")
    cursor.close()
```

### Enabling Snapshot Isolation

For SQL Server instances where snapshot isolation is preferred:

```python
# Enable snapshot isolation at session level
from sqlalchemy import text

# Set this at the beginning of each session
session.execute(text("SET ALLOW_SNAPSHOT_ISOLATION ON"))
session.execute(text("SET READ_COMMITTED_SNAPSHOT ON"))
```

## Advanced Configuration

### Connection Pool Settings

```python
engine = create_engine(
    'mssql+pyodbc://...',
    pool_pre_ping=True,
    pool_recycle=3600,
    max_overflow=10,
    pool_size=10,
    echo=False  # Set to True for debugging
)
```

### Unicode and Collation Support

```python
# Specify collation in your queries or column definitions
from sqlalchemy import text

# In queries, use explicit collation
query = text("SELECT * FROM table WHERE column COLLATE SQL_Latin1_General_CP1_CI_AS = :value")
result = session.execute(query, {"value": "some_value"})
```

## MSSQL-Specific Index Options

### INCLUDE clause

```python
from sqlalchemy import Index
from sqlalchemy.dialects.mssql import INCLUDE

# Include additional columns in index
Index('idx_column', MyTable.column1, include=[MyTable.column2, MyTable.column3])
```

### Filtered Indexes

Filtered indexes are supported through table constraints, but specific filtering is handled in SQL:

```sql
-- Creating filtered index in raw SQL
CREATE NONCLUSTERED INDEX IX_Filtered 
ON MyTable (column1) 
WHERE column1 > 100;
```

## Troubleshooting

### Common Issues and Solutions

#### Transaction-related Exceptions on Azure Synapse Analytics

```python
# Workaround for specific SQL Server/azure issues
from sqlalchemy import event
from sqlalchemy.pool import Pool

@event.listens_for(Pool, "connect")
def configure_connection(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("SET IMPLICIT_TRANSACTIONS OFF")
    cursor.close()
```

#### Unicode and Encoding Issues

```python
# Explicitly specify encoding for PyODBC
engine = create_engine(
    'mssql+pyodbc://...?charset=utf-8',
    # or
    'mssql+pyodbc://...?encoding=utf8'
)
```

### Performance Optimization Tips

1. **Use Connection Pooling**:

   ```python
   engine = create_engine(
       'mssql+pyodbc://...',
       pool_pre_ping=True,
       pool_recycle=3600,
       max_overflow=10,
       pool_size=10
   )
   ```

2. **Configure Proper Timeout Settings**:

   ```python
   engine = create_engine(
       'mssql+pyodbc://...?timeout=60',
       pool_timeout=30,
       pool_recycle=3600
   )
   ```

3. **Use Batch Operations for Large Inserts**:

   ```python
   # Use bulk_insert_mappings for large data sets
   session.bulk_insert_mappings(MyTable, data_list)
   session.commit()
   ```

## Complete Working Example

Here's a full example demonstrating multiple MS SQL features:

```python
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.dialects.mssql import IDENTITY, DATETIME2, JSON, MONEY, UNIQUEIDENTIFIER

Base = declarative_base()

class SalesReport(Base):
    __tablename__ = 'sales_reports'
    
    id = Column(Integer, IDENTITY(start=1, increment=1), primary_key=True)
    report_name = Column(String(255), nullable=False)
    created_at = Column(DATETIME2, nullable=False)
    summary = Column(Text)
    data = Column(JSON)
    total_amount = Column(MONEY)
    guid = Column(UNIQUEIDENTIFIER)

# Create engine and session
engine = create_engine('mssql+pyodbc://user:pass@server/dbname?driver=ODBC+Driver+18+for+SQL+Server')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

# Sample usage
report = SalesReport(
    report_name="Q3 Sales",
    created_at=datetime.now(),
    summary="Quarterly sales data",
    data={"sales": 1000000, "growth": "15%"},
    total_amount=1000000.00
)

session.add(report)
session.commit()
```

## Key Integration Points for Python Developers

1. **Data Type Mapping**: Clear correspondence between Python types and SQL Server types
2. **Connection Patterns**: Different DBAPI drivers and their specific requirements
3. **MSSQL-Specific Constructs**: Built-in functions like try_cast, IDENTITY, DATETIME2, etc.
4. **Performance Configurations**: Pool settings, connection timeouts
5. **Database-Specific Features**: Identity columns, index options, collation support
6. **Error Handling**: Common issues and their resolution patterns
