"""
Script to load account_yoy_summary.sql into pandas DataFrame.
"""

import logging

import pandas as pd
from .data_loader import load_data_from_query_with_logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def load_account_yoy_summary_data(connection_string: str = "") -> pd.DataFrame:
    """
    Load year-over-year account summary data.

    Args:
        connection_string (str): Database connection string

    Returns:
        pd.DataFrame: Year-over-year summary data
    """
    if not connection_string:
        # Return empty DataFrame when no connection string provided
        return pd.DataFrame()

    query = """
    WITH invoice_summary AS (
      SELECT
        a.account_id,
        a.account_name,
        a.account_type,
        EXTRACT(YEAR FROM i.issue_date) AS fiscal_year,
        EXTRACT(MONTH FROM i.issue_date) AS period,
        SUM(i.total_amount) AS total_amount
      FROM finance.invoice i
      JOIN finance.account a ON i.account_id = a.account_id
      WHERE i.status = 'Paid'
      GROUP BY a.account_id, a.account_name, a.account_type, fiscal_year, period
    ),
    yoy_comparison AS (
      SELECT
        account_id,
        account_name,
        account_type,
        fiscal_year,
        period,
        total_amount,
        LAG(total_amount, 1) OVER (
          PARTITION BY account_id, period
          ORDER BY fiscal_year
        ) AS previous_year_amount
      FROM invoice_summary
    )
    SELECT
      account_id,
      account_name,
      account_type,
      fiscal_year,
      period,
      total_amount,
      previous_year_amount,
      (total_amount - previous_year_amount) AS yoy_change,
      CASE
        WHEN previous_year_amount IS NOT NULL AND previous_year_amount != 0
        THEN ((total_amount - previous_year_amount) / previous_year_amount) * 100
        ELSE NULL
      END AS yoy_pct_change
    FROM yoy_comparison
    WHERE previous_year_amount IS NOT NULL
    ORDER BY account_id, fiscal_year, period;
    """

    return load_data_from_query_with_logging(
        query=query,
        connection_string=connection_string,
        operation_name="account_yoy_summary",
    )
