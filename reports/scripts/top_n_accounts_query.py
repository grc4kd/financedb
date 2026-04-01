"""
Script to load top_n_accounts_query.sql into pandas DataFrame.
"""

import pandas as pd
from .data_loader import load_data_from_query_with_logging

import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def load_top_n_accounts_data(connection_string: str = "") -> pd.DataFrame:
    """
    Load top N accounts by YOY growth data from SQL query.

    Returns:
        pd.DataFrame: Top N accounts data
    """
    # SQL query to calculate YOY growth from invoice data
    query = """
    WITH account_revenue AS (
      SELECT
        a.account_id,
        a.account_name,
        EXTRACT(YEAR FROM i.issue_date)::INT AS fiscal_year,
        SUM(i.total_amount) AS total_amount
      FROM finance.invoice i
      JOIN finance.account a ON i.account_id = a.account_id
      GROUP BY a.account_id, a.account_name, EXTRACT(YEAR FROM i.issue_date)::INT
    ),
    yoy_comparison AS (
      SELECT
        account_id,
        account_name,
        fiscal_year,
        total_amount,
        LAG(total_amount, 1) OVER (
          PARTITION BY account_id
          ORDER BY fiscal_year
        ) AS previous_year_amount
      FROM account_revenue
    )
    SELECT
      account_id,
      account_name,
      fiscal_year,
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
    ORDER BY yoy_pct_change DESC
    LIMIT 20;
    """

    return load_data_from_query_with_logging(
        query, connection_string, operation_name="top_n_accounts"
    )
