from unittest.mock import MagicMock, patch

import pandas as pd
import pytest

from reports.scripts.data_loader import load_data_from_query_with_logging


@patch("reports.scripts.data_loader.create_db_engine")
@patch("reports.scripts.data_loader.pd.read_sql")
@patch("reports.scripts.data_loader.logger")
def test_load_data_from_query_with_logging_success(
    mock_logger, mock_read_sql, mock_create_engine
):
    """Test successful data loading with logging"""
    # Arrange
    mock_engine = MagicMock()
    mock_create_engine.return_value = mock_engine
    mock_df = pd.DataFrame({"col1": [1, 2], "col2": [3, 4]})
    mock_read_sql.return_value = mock_df

    query = "SELECT * FROM test_table"
    connection_string = "postgresql://user:pass@localhost:5432/testdb"
    params = (123,)
    operation_name = "test_data"

    # Act
    result = load_data_from_query_with_logging(
        query, connection_string, params, operation_name
    )

    # Assert
    mock_create_engine.assert_called_once_with(connection_string)
    mock_read_sql.assert_called_once_with(query, mock_engine, params=params)
    mock_engine.dispose.assert_called_once()
    mock_logger.info.assert_called_once_with("Successfully loaded test_data data")
    assert result.equals(mock_df)


@patch("reports.scripts.data_loader.create_db_engine")
@patch("reports.scripts.data_loader.pd.read_sql")  # This is what's actually called
@patch("reports.scripts.data_loader.logger")
def test_load_data_from_query_with_logging_exception_handling(
    mock_logger, mock_read_sql, mock_create_engine
):
    """Test exception handling in data loading with logging"""
    # Arrange
    mock_engine = MagicMock()
    mock_create_engine.return_value = mock_engine
    # Make pd.read_sql raise an exception (not engine.read_sql)
    mock_read_sql.side_effect = Exception("Database error")

    query = "SELECT * FROM test_table"
    connection_string = "postgresql://user:pass@localhost:5432/testdb"
    params = (123,)
    operation_name = "test_data"

    # Act & Assert
    with pytest.raises(Exception, match="Database error"):
        load_data_from_query_with_logging(
            query, connection_string, params, operation_name
        )

    # Verify logger.error was called
    mock_logger.error.assert_called_once_with(
        "Error loading test_data data: Database error"
    )
