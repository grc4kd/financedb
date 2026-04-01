# Technical Report Table of Contents:

Snowflake Schema Enablement for Year-over-Year (YOY) Analytics in PostgreSQL (`powerbi` Database)**

---

**1. Executive Summary**
    1.1 Purpose & Scope
    1.2 Business Context: YOY & Multi-Year Reporting Needs
    1.3 High-Level Architecture Overview (Client → PostgreSQL → Analytics Layer)

**2. System prerequisites and Connectivity Framework**
    2.1 PostgreSQL Server & Database Configuration
        2.1.1 Target Environment (`powerbi` database: version, extensions, collation)
        2.1.2 Network & Security Posture (SSL/TLS, firewall rules, IAM or certificate auth)
    2.2 Client Tooling & Connectivity Options
        2.2.1 ODBC/JDBC Drivers for BI Tools (e.g., Power BI, Tableau, Looker)
        2.2.2 Direct SQL/CLI Connectivity (psql, Python `psycopg2`/`asyncpg`, R `DBI`/`RPostgreSQL`)
        2.2.3 API/ETL Layer (optional: dbt for modeling, Airflow for orchestration)
    2.3 Connection Best Practices
        2.3.1 Connection pooling (pgBouncer)
        2.3.2 Read-replica considerations for analytics workloads
        2.3.3 Credential management (AWS Secrets Manager, Azure Key Vault, Vault, etc.)

**3. Schema Architecture Review: Snowflake Model for YOY Analytics**
    3.1 Fact Table Overview
        3.1.1 `fact_transactions` (or equivalent): Transactional facts (e.g., amounts, quantities, timestamps)
        3.1.2 `fact_budgets` / `fact_forecasts`: Optional supporting fact tables
        3.1.3 Critical temporal attributes: `date_key`, `fiscal_period`, `calendar_year`, `fiscal_year`, `reporting_month`
        3.1.4 Granularity & surrogate keys (e.g., `transaction_id`, `account_key`, `object_key`)
    3.2 Dimension & Mapping Layer
        3.2.1 `dim_account`: Chart of accounts (with hierarchy: `segment1`–`segmentN`, `account_type`, `category`, etc.)
        3.2.2 `dim_object`: Business objects (cost center, product, project, region)
        3.2.3 `dim_date` (or `calendar` table): Full temporal reference with YOY mappings (`prev_year_date`, `yoy_calc_date`, `fiscal_yoy_shift`)
        3.2.4 Mapping tables (`map_account_hierarchy`, `map_object_aggregation`)
    3.3 Snowflake Schema Integration & JOIN Paths
        3.3.1 Visual schema diagram (fact → `dim_account`, `dim_object`, `dim_date`)
        3.3.2 JOIN semantics for multi-year rollups

**4. YOY & Multi-Year Analytics: Technical Requirements**
    4.1 Core Use Cases
        4.1.1 YOY period-over-period comparison (e.g., 2024 Jan vs 2023 Jan)
        4.1.2 Year-to-date (YTD) vs prior YTD
        4.1.3 Multi-year rolling averages (3Y, 5Y)
        4.1.4 “Same period last year” vs “Full year prior”
    4.2 Data Model Enhancements for YOY
        4.2.1 Pre-calculated `yoy_period_id` and `yoy_amount` columns? (tradeoff: denorm vs runtime compute)
        4.2.2 Use of window functions: `LAG()`/`LEAD()` over `ORDER BY date_key`
        4.2.3 Self-join strategy (e.g., `fact_transactions` T-1 year on `date_key - 365d`)
        4.2.4 Handling fiscal calendars with offset years
    4.3 Data Consistency & Integrity Constraints
        4.3.1 Temporal referential integrity (`date_key` → `dim_date`)
        4.3.2 Period completeness checks (e.g., no gaps in `calendar_month_id`)
        4.3.3 Handling leap years, fiscal year-end transitions

**5. Report Design Blueprint (SQL-first)**
    5.1 Base View for YOY Comparison
        5.1.1 `v_account_yoy_summary`: Aggregated by account, fiscal_year, period
        5.1.2 YOY delta columns: `yoy_change`, `yoy_pct_change`
        5.1.3 SQL example using CTEs & window functions
    5.2 Drill-Down Report Templates
        5.2.1 Multi-year trend line (by month/period)
        5.2.2 YOY variance waterfall
        5.2.3 Top N accounts by YOY growth
    5.3 Dynamic Parameterization
        5.3.1 Report filters: `p_start_year`, `p_end_year`, `p_account_hierarchy_level`
        5.3.2 SQL-based parameter binding via BI tools or views

**6. Performance Optimization for Large-Scale Analytics**
    6.1 Indexing Strategy
        6.1.1 Composite indexes: `(fiscal_year, period, account_key)`
        6.1.2 BRIN indexes for time-ordered `date_key`
        6.1.3 Covering indexes for join keys
    6.2 Partitioning Considerations
        6.2.1 Range partitioning on `fiscal_year` or `date_key`
        6.2.2 Pruning efficiency for multi-year queries
    6.3 Materialized Views for Pre-Computed YOY
        6.3.1 `mv_yoy_monthly` (refreshed nightly)
        6.3.2 Tradeoffs: freshness vs. Query latency

**7. Integration Path to BI Front-Ends**
    7.1 Power BI / Power Query Setup
        7.1.1 DirectQuery vs. Import mode considerations for large fact tables
        7.1.2 DAX patterns for YOY (e.g., `SAMEPERIODLASTYEAR`, `DATEADD`) — optional, if using imported model
        7.1.3 Optimizing query translation (avoid N+1, push-down)
    7.2 Alternative BI Clients
        7.2.1 Tableau: Custom SQL with `LAG()`/`LEAD()` in calculated fields
        7.2.2 Looker: Explores with YOY parameters
    7.3 Self-Service Analysis: Jupyter + Pandas (via SQLAlchemy)

**8. Validation & Testing Strategy**
    8.1 Test Dataset Generation (synthetic data covering leap years, fiscal year transitions)
    8.2 Query Validation Suite
        8.2.1 YOY logic correctness: manual vs. SQL-computed delta
        8.2.2 Consistency across fiscal and calendar years
        8.2.3 Null/zero handling (e.g., zero sales in prior year)
    8.3 Performance Benchmarking
        8.3.1 Baseline: full-table scan vs. Indexed YOY query
        8.3.2 Scalability to >1B rows

**9. Future Enhancements Roadmap**
    9.1 Real-Time YOY Dashboards (streaming to materialized views)
    9.2 AI-Powered Forecasting Integration (e.g., `tsline` extension for time-series decomposition)
    9.3 Multi-Year Rolling Forecast Views (36-month forward)

**Appendices**
    A. Sample `CREATE TABLE` Statements for Core Objects
    B. YOY SQL Pattern Library (reusable CTEs & functions)
    C. Checklist for Connection & Deployment (Dev → Test → Prod)
    D. References: PostgreSQL Docs, Snowflake Schema Best Practices

---
*End of Table of Contents*
