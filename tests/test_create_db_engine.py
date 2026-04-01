import unittest
from unittest.mock import MagicMock, patch

from reports.scripts.data_loader import DATABASE_URL, create_db_engine


class TestCreateDbEngine(unittest.TestCase):
    @patch("reports.scripts.data_loader.create_engine")
    @patch("reports.scripts.data_loader.logger")
    def test_create_db_engine_with_connection_string(
        self, mock_logger, mock_create_engine
    ):
        """Test creating database engine with a provided connection string"""
        # Arrange
        connection_string = "postgresql://user:pass@localhost:5432/testdb"
        mock_engine = MagicMock()
        mock_create_engine.return_value = mock_engine

        # Act
        result = create_db_engine(connection_string)

        # Assert
        mock_create_engine.assert_called_once_with(connection_string, echo=False)
        mock_logger.info.assert_called_once_with("Database engine created successfully")
        self.assertEqual(result, mock_engine)

    @patch("reports.scripts.data_loader.create_engine")
    @patch("reports.scripts.data_loader.logger")
    def test_create_db_engine_without_connection_string(
        self, mock_logger, mock_create_engine
    ):
        """Test creating database engine without a provided connection string (uses default)"""
        # Arrange
        mock_engine = MagicMock()
        mock_create_engine.return_value = mock_engine

        # Act
        result = create_db_engine()

        # Assert
        mock_create_engine.assert_called_once_with(DATABASE_URL, echo=False)
        mock_logger.info.assert_called_once_with("Database engine created successfully")
        self.assertEqual(result, mock_engine)

    @patch("reports.scripts.data_loader.create_engine")
    @patch("reports.scripts.data_loader.logger")
    def test_create_db_engine_exception_handling(self, mock_logger, mock_create_engine):
        """Test that exceptions are properly raised and logged"""
        # Arrange
        mock_create_engine.side_effect = Exception("Connection failed")

        # Act & Assert
        with self.assertRaises(Exception) as context:
            create_db_engine("invalid_connection_string")

        mock_logger.error.assert_called_once_with(
            "Failed to create database engine: Connection failed (connection_string: provided)"
        )
        self.assertEqual(str(context.exception), "Connection failed")
