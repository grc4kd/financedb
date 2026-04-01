"""
Unified data loader module to consolidate duplicated database query scripts.
Handles database connections, common error handling, and data loading operations.
"""

import logging
import os
from typing import Tuple

import pandas as pd
from sqlalchemy import create_engine

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Database configuration - you can set these as environment variables
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# Create database URL
DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"


def create_db_engine(connection_string: str = ""):
    """
    Create and return database engine.

    Args:
        connection_string (str, optional): Database connection string in the format
            'postgresql://user:password@host:port/database'. If empty, uses the default
            configuration loaded from environment variables (DB_USER, DB_PASSWORD, DB_HOST,
            DB_PORT, DB_NAME).

    Returns:
        Engine: SQLAlchemy engine object for database connections

    Example:
        >>> engine = create_db_engine("postgresql://user:pass@localhost:5432/mydb")
        >>> engine = create_db_engine()  # Uses environment variables
    """
    try:
        if connection_string:
            engine = create_engine(connection_string, echo=False)
        else:
            engine = create_engine(DATABASE_URL, echo=False)
        logger.info("Database engine created successfully")
        return engine
    except Exception as e:
        error_msg = f"Failed to create database engine: {str(e)} (connection_string: {'provided' if connection_string else 'default'})"
        logger.error(error_msg)
        raise


def load_data_from_query(
    query: str, connection_string: str = "", params: Tuple = ()
) -> pd.DataFrame:
    """
    Load data from SQL query into pandas DataFrame.

    Args:
        query (str): SQL query to execute. Must be a valid PostgreSQL query string.
        connection_string (str, optional): Database connection string in the format
            'postgresql://user:password@host:port/database'. If empty, uses the default
            configuration loaded from environment variables.
        params (tuple, optional): Parameters for the SQL query. Must be a tuple of values
            that correspond to placeholders in the query string.

    Returns:
        pd.DataFrame: Query results as DataFrame with appropriate column types

    Raises:
        Exception: If database connection fails or query execution encounters errors.

    Example:
        >>> df = load_data_from_query("SELECT * FROM table WHERE id = %s", "connection_string", (123,))
        >>> df = load_data_from_query("SELECT * FROM table")  # Uses default connection
    """
    engine = None

    try:
        engine = create_db_engine(connection_string)
        df = pd.read_sql(query, engine, params=params)
        return df
    except Exception as e:
        logger.error(f"Error loading data from query: {str(e)}")
        raise
    finally:
        if engine is not None:
            engine.dispose()


def load_data_from_query_with_logging(
    query: str,
    connection_string: str = "",
    params: Tuple = (),
    operation_name: str = "data",
) -> pd.DataFrame:
    """
    Load data from SQL query with logging and error handling.

    Args:
        query (str): SQL query to execute. Must be a valid PostgreSQL query string.
        connection_string (str): Database connection string in the format
            'postgresql://user:password@host:port/database'. Must not be empty or whitespace-only.
        params (tuple, optional): Parameters for the SQL query. Must be a tuple of values
            that correspond to placeholders in the query string.
        operation_name (str, optional): Name of operation for logging purposes. Used in log
            messages to identify the data loading operation.

    Returns:
        pd.DataFrame: Query results as DataFrame with appropriate column types

    Raises:
        ValueError: If no connection string is provided or if connection string is empty/whitespace.
        Exception: If database connection fails or query execution encounters errors.

    Example:
        >>> df = load_data_from_query_with_logging(
        ...     "SELECT * FROM table WHERE id = %s",
        ...     "connection_string",
        ...     (123,),
        ...     "user_data"
        ... )
        >>> df = load_data_from_query_with_logging("SELECT * FROM table")  # Uses default connection
    """
    # Validate connection string
    if not connection_string:
        raise ValueError(
            "No connection string provided. Please provide a valid database connection string."
        )

    # Additional validation - check that connection string is not just whitespace
    if not connection_string.strip():
        raise ValueError("Connection string is empty or contains only whitespace.")

    try:
        engine = create_db_engine(connection_string)
        df = pd.read_sql(query, engine, params=params)
        engine.dispose()
        logger.info(f"Successfully loaded {operation_name} data")
        return df

    except Exception as e:
        logger.error(f"Error loading {operation_name} data: {str(e)}")
        raise
