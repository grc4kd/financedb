"""
Script to load trend_line_query.sql into pandas DataFrame.
"""

import pandas as pd
from .data_loader import load_data_from_query_with_logging

import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def load_trend_line_data(connection_string: str = "") -> pd.DataFrame:
    """
    Load multi-year trend line data from SQL query.

    Returns:
        pd.DataFrame: Trend line analysis data
    """
    # Handle empty connection string
    if not connection_string:
        return pd.DataFrame()

    # SQL query from trend_line_query.sql
    query = """
    -- Multi-year trend line (by month/period)
    -- This query provides the data for trend visualization

    SELECT
      a.account_id,
      a.account_name,
      EXTRACT(YEAR FROM i.issue_date)::INT AS fiscal_year,
      EXTRACT(MONTH FROM i.issue_date)::INT AS period,
      SUM(i.total_amount) AS amount
    FROM finance.invoice i
    JOIN finance.account a ON i.account_id = a.account_id
    GROUP BY
      a.account_id,
      a.account_name,
      EXTRACT(YEAR FROM i.issue_date),
      EXTRACT(MONTH FROM i.issue_date)
    ORDER BY
      a.account_id,
      fiscal_year,
      period;
    """

    return load_data_from_query_with_logging(
        query, connection_string, operation_name="trend_line"
    )
