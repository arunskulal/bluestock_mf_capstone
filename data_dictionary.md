# Mutual Fund Analytics – Data Dictionary

## 1. Project Overview

This data dictionary documents the structure, data types, and business definitions of the ten cleaned datasets used in the Bluestock Mutual Fund Analytics Capstone Project.

The datasets cover mutual fund information, NAV history, assets under management, SIP inflows, category-wise investments, investor transactions, portfolio holdings, scheme performance, and benchmark index movements.

**Data location:** `data/processed/`

**Source location:** `data/raw/`

## 2. Dataset Documentation

### 2.1 Fund Master

**Processed file:** `cleaned_fund_master.csv`  
**Source file:** `01_fund_master.csv`  
**Records:** 40  
**Columns:** 15  
**Dataset grain:** One record per mutual fund scheme.

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | Integer | Unique AMFI scheme identification code. |
| fund_house | String | Name of the mutual fund company or asset management company. |
| scheme_name | String | Official name of the mutual fund scheme. |
| category | String | Broad investment category of the scheme. |
| sub_category | String | More specific classification within the scheme category. |
| plan | String | Scheme plan classification, such as Direct or Regular. |
| launch_date | Date | Date on which the mutual fund scheme was launched. |
| benchmark | String | Market index or benchmark used to compare scheme performance. |
| expense_ratio_pct | Float | Annual scheme expense ratio expressed as a percentage. |
| exit_load_pct | Float | Exit load charged when investors redeem units, expressed as a percentage. |
| min_sip_amount | Integer | Minimum investment amount required for a SIP. |
| min_lumpsum_amount | Integer | Minimum amount required for a lump-sum investment. |
| fund_manager | String | Name of the fund manager responsible for managing the scheme. |
| risk_category | String | Risk classification assigned to the mutual fund scheme. |
| sebi_category_code | String | SEBI classification code associated with the scheme. |

### 2.2 NAV History

**Processed file:** `cleaned_nav_history.csv`  
**Source file:** `02_nav_history.csv`  
**Records:** 46,000  
**Columns:** 3  
**Dataset grain:** One record per scheme per NAV date.

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | Integer | AMFI identification code of the mutual fund scheme. |
| date | Date | Date on which the Net Asset Value was recorded. |
| nav | Float | Net Asset Value per mutual fund unit on the specified date. |

### 2.3 AUM by Fund House

**Processed file:** `cleaned_aum_by_fund_house.csv`  
**Source file:** `03_aum_by_fund_house.csv`  
**Records:** 90  
**Columns:** 5  
**Dataset grain:** One record per fund house per reporting date.

| Column | Data Type | Business Definition |
|---|---|---|
| date | Date | Reporting date for the assets under management data. |
| fund_house | String | Name of the mutual fund company or asset management company. |
| aum_lakh_crore | Float | Total assets under management expressed in lakh crore rupees. |
| aum_crore | Integer | Total assets under management expressed in crore rupees. |
| num_schemes | Integer | Number of mutual fund schemes managed by the fund house. |

### 2.4 Monthly SIP Inflows

**Processed file:** `cleaned_monthly_sip_inflows.csv`  
**Source file:** `04_monthly_sip_inflows.csv`  
**Records:** 48  
**Columns:** 6  
**Dataset grain:** One record per reporting month.

| Column | Data Type | Business Definition |
|---|---|---|
| month | Date (YYYY-MM) | Month for which SIP statistics are reported. |
| sip_inflow_crore | Integer | Total amount invested through Systematic Investment Plans during the month, in crore rupees. |
| active_sip_accounts_crore | Float | Number of active SIP accounts, expressed in crore. |
| new_sip_accounts_lakh | Float | Number of newly registered SIP accounts during the month, expressed in lakh. |
| sip_aum_lakh_crore | Float | Assets under management attributable to SIP investments, expressed in lakh crore rupees. |
| yoy_growth_pct | Float | Year-over-year percentage growth in SIP inflows compared with the corresponding previous-year period. |

**Data quality note:** Twelve missing values in `yoy_growth_pct` for January–December 2022 were retained because previous-year comparison data was unavailable.

### 2.5 Category Inflows

**Processed file:** `cleaned_category_inflows.csv`  
**Source file:** `05_category_inflows.csv`  
**Records:** 144  
**Columns:** 3  
**Dataset grain:** One record per investment category per reporting month.

| Column | Data Type | Business Definition |
|---|---|---|
| month | Date (YYYY-MM) | Reporting month for the category-wise investment data. |
| category | String | Mutual fund investment category. |
| net_inflow_crore | Float | Net amount invested in the category during the month, in crore rupees. Positive values indicate net inflows and negative values indicate net outflows. |

### 2.6 Industry Folio Count

**Processed file:** `cleaned_industry_folio_count.csv`  
**Source file:** `06_industry_folio_count.csv`  
**Records:** 21  
**Columns:** 6  
**Dataset grain:** One record per reporting month.

| Column | Data Type | Business Definition |
|---|---|---|
| month | Date (YYYY-MM) | Reporting month for mutual fund folio statistics. |
| total_folios_crore | Float | Total number of mutual fund investor folios, expressed in crore. |
| equity_folios_crore | Float | Number of equity mutual fund folios, expressed in crore. |
| debt_folios_crore | Float | Number of debt mutual fund folios, expressed in crore. |
| hybrid_folios_crore | Float | Number of hybrid mutual fund folios, expressed in crore. |
| others_folios_crore | Float | Number of folios belonging to other mutual fund categories, expressed in crore. |

### 2.7 Scheme Performance

**Processed file:** `cleaned_scheme_performance.csv`  
**Source file:** `07_scheme_performance.csv`  
**Records:** 40  
**Columns:** 24  
**Dataset grain:** One record per mutual fund scheme.

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | Integer | AMFI identification code of the mutual fund scheme. |
| scheme_name | String | Name of the mutual fund scheme. |
| fund_house | String | Name of the mutual fund company managing the scheme. |
| category | String | Investment category of the scheme. |
| plan | String | Scheme plan classification, such as Direct or Regular. |
| return_1yr_pct | Float | Scheme return over the previous one-year period, expressed as a percentage. |
| return_3yr_pct | Float | Scheme return over the previous three-year period, expressed as a percentage. |
| return_5yr_pct | Float | Scheme return over the previous five-year period, expressed as a percentage. |
| benchmark_3yr_pct | Float | Three-year return of the scheme's benchmark index, expressed as a percentage. |
| alpha | Float | Measure of scheme performance relative to its expected or benchmark-adjusted return. |
| beta | Float | Measure of the scheme's sensitivity to movements in the benchmark market. |
| sharpe_ratio | Float | Risk-adjusted return measure based on excess return relative to volatility. |
| sortino_ratio | Float | Risk-adjusted return measure that considers downside volatility. |
| std_dev_ann_pct | Float | Annualised standard deviation of scheme returns, expressed as a percentage. |
| max_drawdown_pct | Float | Maximum observed peak-to-trough decline in scheme value, expressed as a percentage. |
| aum_crore | Integer | Assets under management of the scheme, expressed in crore rupees. |
| expense_ratio_pct | Float | Annual scheme expense ratio expressed as a percentage. |
| morningstar_rating | Integer | Morningstar rating recorded for the scheme. |
| risk_grade | String | Risk classification or grade assigned to the scheme. |
| return_1yr_pct_anomaly | Boolean | Flag indicating whether the one-year return was identified as an anomaly during data validation. |
| return_3yr_pct_anomaly | Boolean | Flag indicating whether the three-year return was identified as an anomaly during data validation. |
| return_5yr_pct_anomaly | Boolean | Flag indicating whether the five-year return was identified as an anomaly during data validation. |
| benchmark_3yr_pct_anomaly | Boolean | Flag indicating whether the three-year benchmark return was identified as an anomaly during data validation. |
| expense_ratio_valid | Boolean | Flag indicating whether the expense ratio passed the implemented validation checks. |

### 2.8 Investor Transactions

**Processed file:** `cleaned_investor_transactions.csv`  
**Source file:** `08_investor_transactions.csv`  
**Records:** 32,778  
**Columns:** 13  
**Dataset grain:** One record per investor transaction.

| Column | Data Type | Business Definition |
|---|---|---|
| investor_id | String | Unique identifier assigned to an investor in the dataset. |
| transaction_date | Date | Date on which the investment transaction occurred. |
| amfi_code | Integer | AMFI identification code of the mutual fund scheme involved in the transaction. |
| transaction_type | String | Type of transaction, such as SIP, Lumpsum or Redemption. |
| amount_inr | Integer | Transaction amount expressed in Indian rupees. |
| state | String | Indian state associated with the investor's location. |
| city | String | City associated with the investor's location. |
| city_tier | String | Classification of the investor's city by tier. |
| age_group | String | Age-group classification of the investor. |
| gender | String | Gender category recorded for the investor. |
| annual_income_lakh | Float | Investor's annual income expressed in lakh rupees. |
| payment_mode | String | Payment method used for the transaction. |
| kyc_status | String | Know Your Customer verification status of the investor. |

### 2.9 Portfolio Holdings

**Processed file:** `cleaned_portfolio_holdings.csv`  
**Source file:** `09_portfolio_holdings.csv`  
**Records:** 322  
**Columns:** 8  
**Dataset grain:** One record per scheme-stock combination per portfolio date.

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | Integer | AMFI identification code of the mutual fund scheme holding the stock. |
| stock_symbol | String | Stock market trading symbol of the holding. |
| stock_name | String | Name of the company or security held in the portfolio. |
| sector | String | Industry sector to which the holding belongs. |
| weight_pct | Float | Percentage weight of the holding in the mutual fund portfolio. |
| market_value_cr | Float | Market value of the holding, expressed in crore rupees. |
| current_price_inr | Float | Recorded current price of the holding in Indian rupees. |
| portfolio_date | Date | Date associated with the portfolio holdings snapshot. |

### 2.10 Benchmark Indices

**Processed file:** `cleaned_benchmark_indices.csv`  
**Source file:** `10_benchmark_indices.csv`  
**Records:** 8,050  
**Columns:** 3  
**Dataset grain:** One record per benchmark index per trading date.

| Column | Data Type | Business Definition |
|---|---|---|
| date | Date | Trading date on which the benchmark index value was recorded. |
| index_name | String | Name or identifier of the market benchmark index. |
| close_value | Float | Closing value of the benchmark index on the specified trading date. |

## 3. Data Types and Storage Conventions

The data types documented above represent the logical types of the columns as read from the cleaned CSV files.

- **Integer:** Whole-number values, such as scheme codes and transaction amounts.
- **Float:** Numeric values that may contain decimal places.
- **String:** Text-based values, such as names, categories and identifiers.
- **Date:** Calendar dates or reporting months. CSV files store these as text in a consistent date format.
- **Boolean:** True/False validation flags.

Date formatting conventions:

- Full dates: `YYYY-MM-DD`
- Monthly dates: `YYYY-MM`

## 4. Data Quality Notes

The following data quality checks were performed during preprocessing:

1. Checked datasets for missing values.
2. Checked for duplicate records.
3. Removed leading and trailing whitespace from text columns.
4. Converted date-related columns into datetime format before exporting.
5. Validated applicable numeric fields.
6. Checked relevant business-key combinations for duplicate records.
7. Retained the twelve unavailable SIP year-over-year growth values rather than replacing them with artificial values.
8. Added anomaly and validation flags to the scheme performance dataset.

## 5. Summary of Cleaned Datasets

| Dataset | Records | Columns |
|---|---:|---:|
| Fund Master | 40 | 15 |
| NAV History | 46,000 | 3 |
| AUM by Fund House | 90 | 5 |
| Monthly SIP Inflows | 48 | 6 |
| Category Inflows | 144 | 3 |
| Industry Folio Count | 21 | 6 |
| Scheme Performance | 40 | 24 |
| Investor Transactions | 32,778 | 13 |
| Portfolio Holdings | 322 | 8 |
| Benchmark Indices | 8,050 | 3 |
| **Total** | **86,733** | **86** |

---

**Document:** Mutual Fund Analytics Capstone – Data Dictionary  
**Version:** 1.0  
**Purpose:** Documentation of cleaned datasets for analysis, database integration and reporting.