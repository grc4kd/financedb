"""
Configuration file for financial dashboard
"""

import os

# Base directory for data files
BASE_DATA_DIR = "reports/scripts/output"

# CSV file paths
ACCOUNT_YOY_FILE = os.path.join(BASE_DATA_DIR, "account_yoy_summary.csv")
TOP_N_ACCOUNTS_FILE = os.path.join(BASE_DATA_DIR, "top_n_accounts.csv")
TREND_LINE_FILE = os.path.join(BASE_DATA_DIR, "trend_line.csv")
YOY_WATERFALL_FILE = os.path.join(BASE_DATA_DIR, "yoy_waterfall.csv")
ACCOUNT_YOY_PARAMS_FILE = os.path.join(BASE_DATA_DIR, "account_yoy_summary_params.csv")

# Output directory
OUTPUT_DIR = "reports/dashboard"

# Default plot settings
DEFAULT_DPI = 300
DEFAULT_FIGURE_SIZE = (15, 10)
DEFAULT_HIST_BINS = 20
