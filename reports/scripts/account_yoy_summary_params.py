"""
Script to load account_yoy_summary_params.sql into pandas DataFrame.
"""

import logging

import pandas as pd
from .data_loader import load_data_from_query

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def load_account_yoy_summary_params_data(
    connection_string: str = "",
    start_year: int = 2023,
    end_year: int = 2024,
) -> pd.DataFrame:
    """
    Load parameterized account YOY summary data from SQL query.

    Args:
        connection_string (str): Database connection string.
        start_year (int): Start year for the report (inclusive).
        end_year (int): End year for the report (inclusive).

    Returns:
        pd.DataFrame: Parameterized account YOY summary data
    """
    # Return empty DataFrame if no connection string is provided
    if not connection_string:
        return pd.DataFrame()

    # SQL query using CTEs for YOY comparison with dynamic filters
    # PostgreSQL syntax with EXTRACT() for date parts
    query = """
    WITH invoice_summary AS (
      SELECT
        a.account_id,
        a.account_name,
        a.account_type,
        EXTRACT(YEAR FROM i.issue_date) AS fiscal_year,
        EXTRACT(MONTH FROM i.issue_date) AS period,
        SUM(id.line_total) AS total_amount
      FROM finance.invoice i
      JOIN finance.account a ON i.account_id = a.account_id
      JOIN finance.invoicedetails id ON i.invoice_id = id.invoice_id
      WHERE EXTRACT(YEAR FROM i.issue_date) BETWEEN %s AND %s
      GROUP BY a.account_id, a.account_name, a.account_type, fiscal_year, period
    ),
    payment_summary AS (
      SELECT
        a.account_id,
        a.account_name,
        a.account_type,
        EXTRACT(YEAR FROM p.payment_date) AS fiscal_year,
        EXTRACT(MONTH FROM p.payment_date) AS period,
        SUM(p.amount) AS total_amount
      FROM finance.payment p
      JOIN finance.account a ON p.account_id = a.account_id
      WHERE EXTRACT(YEAR FROM p.payment_date) BETWEEN %s AND %s
      GROUP BY a.account_id, a.account_name, a.account_type, fiscal_year, period
    ),
    combined_summary AS (
      SELECT * FROM invoice_summary
      UNION ALL
      SELECT * FROM payment_summary
    ),
    aggregated_summary AS (
      SELECT
        account_id,
        account_name,
        account_type,
        fiscal_year,
        period,
        SUM(total_amount) AS total_amount
      FROM combined_summary
      GROUP BY account_id, account_name, account_type, fiscal_year, period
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
      FROM aggregated_summary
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
    ORDER BY account_id, fiscal_year, period
    """

    try:
        return load_data_from_query(
            query,
            connection_string,
            params=(start_year, end_year, start_year, end_year),
        )
    except Exception as e:
        logger.error(f"Error loading account_yoy_summary_params data: {str(e)}")
        raise
