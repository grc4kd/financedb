import os
from urllib.parse import quote_plus
from .account_yoy_summary import load_account_yoy_summary_data
from .account_yoy_summary_params import load_account_yoy_summary_params_data
from .top_n_accounts_query import load_top_n_accounts_data
from .trend_line_query import load_trend_line_data
from .yoy_waterfall_query import load_yoy_waterfall_data


def build_connection_string(username, password, host, port, database):
    """Build a PostgreSQL connection string."""
    return f"postgresql://{username}:{quote_plus(password)}@{host}:{port}/{database}"


# Read sensitive information from environment variables
db_user = "postgres"
db_password = os.environ.get("DB_PASSWORD")
if not db_password:
    raise ValueError("DB_PASSWORD environment variable is not set")

# Change these settings for your script
db_host = "172.17.0.3"
db_port = "5432"
db_name = "powerbi"

# Connection string builder can be used for dynamic variables from environment or API
connection_string = build_connection_string(
    db_user, db_password, db_host, db_port, db_name
)

output_dir = "./output"

os.makedirs(output_dir, exist_ok=True)

print("Loading account_yoy_summary_data...")
df = load_account_yoy_summary_data(connection_string)
df.to_csv(f"{output_dir}/account_yoy_summary.csv", index=False)
print(f"  Rows: {len(df)}, Columns: {len(df.columns)}")

print("Loading account_yoy_summary_params_data...")
df = load_account_yoy_summary_params_data(connection_string, 2023, 2024)
df.to_csv(f"{output_dir}/account_yoy_summary_params.csv", index=False)
print(f"  Rows: {len(df)}, Columns: {len(df.columns)}")

print("Loading top_n_accounts_data...")
df = load_top_n_accounts_data(connection_string)
df.to_csv(f"{output_dir}/top_n_accounts.csv", index=False)
print(f"  Rows: {len(df)}, Columns: {len(df.columns)}")

print("Loading trend_line_data...")
df = load_trend_line_data(connection_string)
df.to_csv(f"{output_dir}/trend_line.csv", index=False)
print(f"  Rows: {len(df)}, Columns: {len(df.columns)}")

print("Loading yoy_waterfall_data...")
df = load_yoy_waterfall_data(connection_string)
df.to_csv(f"{output_dir}/yoy_waterfall.csv", index=False)
print(f"  Rows: {len(df)}, Columns: {len(df.columns)}")

print("\nAll data saved to output/ directory")
