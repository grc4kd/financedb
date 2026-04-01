# database_config.py
"""
Database configuration module for Power BI Finance Dashboard.
Supports both PostgreSQL and MSSQL connections.
"""

import os
from typing import Dict, Any
from sqlalchemy.engine import URL

# Database connection parameters
DB_USER = os.getenv("DB_USER", "username")
DB_PASSWORD = os.getenv("DB_PASSWORD")  # must be set in env
DB_HOST = os.getenv("DB_HOST", "localhost")  # set to remote as applicable
DB_PORT = os.getenv("DB_PORT", "1433")  # default port number for SQL Server
DB_NAME = os.getenv("DB_NAME", "financedb")  # use a user database during logon
DB_TYPE = os.getenv("DB_TYPE", "mssql")  # Default to MSSQL connection provider


# Connection string generation
def get_database_url() -> URL:
    """Generate database connection string based on database type."""
    if DB_TYPE == "postgresql":
        # use a SQLAlchemy to create connection strings
        return URL.create(
            drivername="postgresql",
            username=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST,
            port=int(DB_PORT),
            database=DB_NAME,
        )
    elif DB_TYPE == "mssql":
        # Command Timeout is not part of connection string, it's a command property
        # Application Name is set as part of connection string
        return URL.create(
            drivername="mssql+pyodbc",
            username=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST,
            port=int(DB_PORT),
            database=DB_NAME,
            query={
                "driver": "ODBC Driver 18 for SQL Server",
                "Persist Security Info": "True",
                "Pooling": "False",
                "MultipleActiveResultSets": "False",
                "Encrypt": "yes",
                "TrustServerCertificate": "yes",
                "Application Name": "seed_database.py",
            },
        )
    else:
        raise ValueError(f"Unsupported database type: {DB_TYPE}")


# Database-specific parameter binding
def get_parameter_binding_style() -> str:
    """Return parameter binding style for current database type."""
    if DB_TYPE == "postgresql":
        return "named"  # PostgreSQL uses named parameters
    elif DB_TYPE == "mssql":
        return "?"  # MSSQL uses ? placeholders (positional)
    else:
        raise ValueError(f"Unsupported database type: {DB_TYPE}")


# Database configuration dictionary
DATABASE_CONFIG: Dict[str, Any] = {
    "user": DB_USER,
    "password": DB_PASSWORD,
    "host": DB_HOST,
    "port": DB_PORT,
    "database": DB_NAME,
    "type": DB_TYPE,
    "url": get_database_url(),
    "parameter_style": get_parameter_binding_style(),
}
