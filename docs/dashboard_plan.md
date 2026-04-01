# Power BI/SSRS Dashboard Report Design Plan

This document outlines a comprehensive plan for implementing Power BI/SSRS dashboard report designs using
direct SQL queries and standard year-over-year reports based on the provided ssrs_templates.json.

## Overview

The implementation leverages four key SQL queries for year-over-year (YOY) analysis to create three distinct dashboard reports:

1. Year-over-Year Comparison Dashboard
2. Top Accounts by YOY Growth Report
3. Year-over-Year Variance Waterfall Report

## Executive Summary

This financial dashboard provides a comprehensive analysis of revenue trends, year-over-year performance, and
account-level financial performance. Based on the data from the Power BI clone system, key findings include:

- Top performing accounts show strong revenue growth with significant year-over-year increases
- Revenue trends vary by account with some showing consistent growth while others show decline
- The dashboard highlights both positive and negative financial movements across the organization

## Key Findings and Visualizations

### 1. Top 10 Accounts by YOY Growth

The bar chart shows the top 10 accounts with the highest year-over-year percentage changes, with Acme Corporation
showing the most dramatic growth.

### 2. Average YOY Change by Account

This horizontal bar chart displays the average year-over-year change for each account, giving insights into overall
performance patterns.

### 3. Monthly Revenue Trends

The line chart shows revenue trends over months for the top 5 revenue-generating accounts, revealing seasonal patterns
and growth trajectories.

### 4. YOY Change Distribution

The histogram represents the distribution of year-over-year changes across all accounts, indicating how many accounts
experienced positive growth versus decline.

### 5. Financial Summary Statistics

Key metrics summarizing the overall financial performance, including average changes and extreme values that show the
range of financial performance.

### 6. Account Revenue Over Time

Individual time series charts for the top 3 revenue-generating accounts, showing their revenue progression over time.

## Data Sources and Queries

### 1. Account Year-over-Year Summary (account_yoy_summary)

**Query Purpose**: Provides year-over-year comparison data for each account with period-by-period comparisons

- **Usage**: Year-over-Year Comparison Dashboard
- **Key Columns**: account_id, account_name, fiscal_year, period, total_amount, previous_year_amount, yoy_change, yoy_pct_change
- **SQL Features**: Uses Common Table Expressions (CTEs) and LAG window functions for YOY calculations

### 2. Top N Accounts by YOY Growth (top_n_accounts)

**Query Purpose**: Identifies top 20 accounts with highest year-over-year growth for strategic focus

- **Usage**: Top Accounts by YOY Growth Report
- **Key Columns**: account_id, account_name, fiscal_year, total_amount, previous_year_amount, yoy_change, yoy_pct_change
- **SQL Features**: Aggregates revenue by account, calculates YOY changes, and orders by growth percentage

### 3. Trend Line Data (trend_line)

**Query Purpose**: Provides period-by-period revenue trends for accounts

- **Usage**: Year-over-Year Comparison Dashboard
- **Key Columns**: account_id, account_name, fiscal_year, period, total_amount
- **SQL Features**: Simple aggregation by account and time period

### 4. YOY Waterfall Analysis (yoy_waterfall)

**Query Purpose**: Provides complete year-over-year variance analysis with account breakdown

- **Usage**: Year-over-Year Variance Waterfall Report
- **Key Columns**: account_id, account_name, fiscal_year, total_amount, previous_year_amount, yoy_change, yoy_pct_change
- **SQL Features**: Comprehensive YOY calculations with proper data ordering

## Report Templates and Visualizations

### 1. Year-over-Year Comparison Dashboard

- **Data Source**: account_yoy_summary
- **Visualizations**:
  - **Table**: Account details with year-over-year changes
  - **Line Chart**: Time series trend of revenue by account
- **Parameters**:
  - p_start_year: 2020
  - p_end_year: 2023
  - p_account_hierarchy_level: department

### 2. Top Accounts by YOY Growth Report

- **Data Source**: top_n_accounts
- **Visualizations**:
  - **Bar Chart**: Top 20 accounts by YOY percentage change
- **Parameters**:
  - p_limit: 20

### 3. Year-over-Year Variance Waterfall Report

- **Data Source**: yoy_waterfall
- **Visualizations**:
  - **Waterfall Chart**: Shows revenue variance by account
- **Parameters**:
  - p_start_year: 2020
  - p_end_year: 2023

## Business Insights

### Positive Trends

- Several accounts demonstrate significant growth with YOY changes exceeding 50%
- The overall revenue is increasing consistently across most accounts

### Areas for Concern

- Some accounts show declining trends with negative YOY changes
- Seasonal variations indicate periods of lower revenue generation

## Recommendations

### Strategic Focus

1. Identify the success factors of high-growth accounts and replicate those strategies
2. Allocate additional resources to top performing accounts
3. Develop intervention plans for accounts showing declining performance

### Performance Monitoring

- Establish regular monitoring of key accounts
- Implement early warning systems for declining performance
- Create benchmarks for sustainable growth

This dashboard provides a foundation for strategic financial decision-making, enabling better resource allocation and
performance management across the organization.

## Power BI Implementation Plan

### Phase 1: Data Model Setup

1. Create tables from the SQL queries in Power BI
2. Establish relationships between account and invoice tables
3. Implement calculated columns for:
   - Year-over-Year change in amount
   - Year-over-Year percentage change
   - Period grouping (fiscal year/period)

### Phase 2: Dashboard Creation

1. **Summary Dashboard**:
   - KPI cards showing overall revenue, growth trends, top performing accounts
   - Time series visualization of revenue trends
   - Account hierarchy filters

2. **Account Analysis Section**:
   - Account performance breakdown
   - Comparison charts showing YOY differences
   - Drill-down capabilities by account level

3. **Trend Analysis**:
   - Interactive line charts showing period-by-period trends
   - Comparison between years
   - Forecasting capabilities

### Phase 3: Parameter Implementation

- Use Power BI parameters for:
  - Date range filtering (start_year, end_year)
  - Account hierarchy level selection
  - Top N selection
- Implement slicers for:
  - Account filters
  - Time periods
  - Account types

### Phase 4: Visual Design

- **Color coding**: Use consistent color palettes for different time periods
- **Data labels**: Include percentage changes clearly
- **Interactivity**: Implement drill-down capabilities
- **Responsive design**: Ensure dashboard works at different resolutions

## SSRS Implementation Plan

### Report Definition

1. **Report Datasets**:
   - Create 4 datasets that mirror the SQL queries in ssrs_templates.json
   - Each dataset will feed into specific report components

2. **Report Layout**:
   - **Main Dashboard Report**: Combines all visualizations in one report
   - **Account Detail Reports**: Separate reports for each account with detailed analysis
   - **Comparison Reports**: Side-by-side comparison between years

3. **Parameters**:
   - Start year/end year parameters for filtering
   - Top N parameter for limited display
   - Account hierarchy level
   - Date range selectors

### Implementation Architecture

1. **Data Access Layer**:
   - Direct SQL query execution against data source
   - Parameterized queries for flexibility
   - Error handling for connection and execution failures

2. **Report Components**:
   - Tables with summary data
   - Line charts for trend visualization
   - Bar charts for performance comparison
   - Waterfall charts for variance analysis

3. **Deployment**:
   - Report server or cloud hosting
   - Role-based security access
   - Scheduling capabilities for automated refresh

## Integration with Existing Codebase

### Python Data Access Layer

- Utilize existing report scripts in the reports/scripts directory
- Connect to database using established connection patterns
- Maintain consistency with current database configuration approach
- Follow the existing pattern in data_loader.py for robust database connections

### Data Pipeline

1. **Data Extraction**: SQL queries with standard year-over-year calculations
2. **Data Transformation**: Processing in Power BI/SSRS for visualization
3. **Data Loading**: Dashboard refresh and report generation

## Technical Considerations

### Database Schema Understanding

Based on models:

- **Account table** (dbo.account): Primary account information
- **Invoice table** (dbo.invoice): Invoice records with amounts and dates
- Relationships: Invoice.account_id → Account.account_id

### SQL Execution Environment

- Database type: PostgreSQL (as shown in data_loader.py)
- Connection pattern: Established with environment variables
- Query patterns: Use of Common Table Expressions (CTEs) for complex calculations

### Performance Optimization

- Indexes: Ensure proper indexing on account_id, issue_date, and status
- Query optimization: Pre-aggregated views or materialized CTEs as needed
- Filtering: Use WHERE clause filters to reduce dataset size

## Future Enhancement Considerations

1. **Advanced Analytics**:
   - Forecasting models
   - Machine learning predictions for account growth
   - Anomaly detection

2. **Integration with External Data**:
   - Customer relationship management (CRM)
   - Market data feeds
   - Economic indicators

3. **Mobile and Web Access**:
   - Responsive web dashboard
   - Mobile-friendly interfaces
   - API integration capabilities
