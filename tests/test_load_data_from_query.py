import unittest
from unittest.mock import MagicMock, patch

import pandas as pd
from pandas.testing import assert_frame_equal

from reports.scripts.data_loader import (
    load_data_from_query,
    load_data_from_query_with_logging,
)


class TestLoadDataFromQuery(unittest.TestCase):
    @patch("reports.scripts.data_loader.create_db_engine")
    @patch("pandas.read_sql")
    def test_load_data_from_query_success(self, mock_read_sql, mock_create_engine):
        # Arrange
        mock_engine = MagicMock()
        mock_create_engine.return_value = mock_engine
        mock_df = pd.DataFrame({"col1": [1, 2], "col2": [3, 4]})
        mock_read_sql.return_value = mock_df

        query = "SELECT * FROM test_table"
        connection_string = "postgresql://user:pass@localhost:5432/testdb"
        params = ()

        # Act
        result = load_data_from_query(query, connection_string, params)

        # Assert
        mock_create_engine.assert_called_once_with(connection_string)
        mock_read_sql.assert_called_once_with(query, mock_engine, params=params)
        mock_engine.dispose.assert_called_once()
        assert_frame_equal(result, mock_df)

    @patch("reports.scripts.data_loader.create_db_engine")
    @patch("pandas.read_sql")
    def test_load_data_from_query_exception(self, mock_read_sql, mock_create_engine):
        # Arrange
        mock_engine = MagicMock()
        mock_create_engine.return_value = mock_engine
        # Make read_sql raise an exception to simulate failure
        mock_read_sql.side_effect = Exception("Query error")

        query = "SELECT * FROM test_table"
        connection_string = "postgresql://user:pass@localhost:5432/testdb"
        params = ()

        # Act & Assert
        with self.assertRaises(Exception) as context:
            load_data_from_query(query, connection_string, params)

        # Verify that dispose was called even when exception occurs
        mock_engine.dispose.assert_called_once()
        self.assertIn("Query error", str(context.exception))

    @patch("reports.scripts.data_loader.create_engine")
    def test_load_data_from_query_with_logging_no_connection_string(
        self, mock_create_engine
    ):
        # Arrange
        query = "SELECT * FROM test_table"
        connection_string = ""  # Empty connection string
        params = ()
        operation_name = "test"

        # Act & Assert
        with self.assertRaises(ValueError) as context:
            load_data_from_query_with_logging(
                query, connection_string, params, operation_name
            )

        # Verify that create_engine was never called
        mock_create_engine.assert_not_called()
        self.assertIn("No connection string provided", str(context.exception))

    @patch("reports.scripts.data_loader.create_engine")
    def test_load_data_from_query_with_logging_whitespace_connection_string(
        self, mock_create_engine
    ):
        # Arrange
        query = "SELECT * FROM test_table"
        connection_string = "   "  # Whitespace only connection string
        params = ()
        operation_name = "test"

        # Act & Assert
        with self.assertRaises(ValueError) as context:
            load_data_from_query_with_logging(
                query, connection_string, params, operation_name
            )

        # Verify that create_engine was never called
        mock_create_engine.assert_not_called()
        self.assertIn("empty or contains only whitespace", str(context.exception))
