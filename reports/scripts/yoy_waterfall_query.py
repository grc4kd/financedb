"""
Script to load yoy_waterfall_query.sql into pandas DataFrame.
"""

import pandas as pd
from .data_loader import load_data_from_query_with_logging

import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def load_yoy_waterfall_data(connection_string: str = "") -> pd.DataFrame:
    """
    Load YOY waterfall data from SQL query.

    Returns:
        pd.DataFrame: Waterfall analysis data
    """
    # If no connection string provided, return empty DataFrame
    if not connection_string:
        return pd.DataFrame()  # SQL query from yoy_waterfall_query.sql

    query = """
    -- YOY variance waterfall
    -- This query calculates the variance components for waterfall visualization
    -- Using invoice and payment as the transactional fact tables

    WITH combined_transactions AS (
      SELECT
        iv.account_id,
        EXTRACT(YEAR FROM issue_date) AS fiscal_year,
        EXTRACT(MONTH FROM issue_date) AS period,
        total_amount AS amount,
        'invoice' AS transaction_type
      FROM finance.invoice iv

      UNION ALL

      SELECT
        py.account_id,
        EXTRACT(YEAR FROM payment_date) AS fiscal_year,
        EXTRACT(MONTH FROM payment_date) AS period,
        amount AS amount,
        'payment' AS transaction_type
      FROM finance.payment py
    ),
    yoy_summary AS (
      SELECT
        account_id,
        account_name,
        fiscal_year,
        period,
        SUM(amount) AS total_amount
      FROM (
        SELECT
          ct.account_id,
          a.account_name,
          ct.fiscal_year,
          ct.period,
          ct.amount
        FROM combined_transactions ct
        JOIN finance.account a ON ct.account_id = a.account_id
      ) sub
      GROUP BY account_id, account_name, fiscal_year, period
    ),
    variance_components AS (
      SELECT
        account_id,
        account_name,
        fiscal_year,
        period,
        total_amount,
        LAG(total_amount, 1) OVER (
          PARTITION BY account_id, period
          ORDER BY fiscal_year
        ) AS previous_year_amount,
        (total_amount - LAG(total_amount, 1) OVER (
          PARTITION BY account_id, period
          ORDER BY fiscal_year
        )) AS yoy_change,
        CASE
          WHEN LAG(total_amount, 1) OVER (
            PARTITION BY account_id, period
            ORDER BY fiscal_year
          ) IS NOT NULL
          AND LAG(total_amount, 1) OVER (
            PARTITION BY account_id, period
            ORDER BY fiscal_year
          ) != 0
          THEN ((total_amount - LAG(total_amount, 1) OVER (
            PARTITION BY account_id, period
            ORDER BY fiscal_year
          )) / LAG(total_amount, 1) OVER (
            PARTITION BY account_id, period
            ORDER BY fiscal_year
          )) * 100
          ELSE NULL
        END AS yoy_pct_change
      FROM yoy_summary
    )
    SELECT
      account_id,
      account_name,
      fiscal_year,
      period,
      total_amount,
      previous_year_amount,
      yoy_change,
      yoy_pct_change,
      -- Waterfall components
      CASE WHEN yoy_change > 0 THEN yoy_change ELSE 0 END AS positive_change,
      CASE WHEN yoy_change < 0 THEN ABS(yoy_change) ELSE 0 END AS negative_change
    FROM variance_components
    WHERE previous_year_amount IS NOT NULL
    """

    return load_data_from_query_with_logging(
        query, connection_string, operation_name="yoy_waterfall"
    )
