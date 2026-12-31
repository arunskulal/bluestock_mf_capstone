-- ============================================================
-- MUTUAL FUND ANALYTICS CAPSTONE
-- File: queries.sql
-- Purpose: Analytical SQL queries for mutual fund analysis
-- Database: mutual_fund_analytics.db
-- ============================================================


-- ============================================================
-- QUERY 1: Top 5 Fund Houses by Assets Under Management (AUM)
-- Objective: Identify the top five fund houses based on their
--            AUM on the latest available reporting date.
-- ============================================================

SELECT
    a.fund_house,
    d.full_date AS reporting_date,
    SUM(a.aum_crore) AS total_aum_crore,
    SUM(a.num_schemes) AS total_schemes
FROM fact_aum a
JOIN dim_date d
    ON a.date_key = d.date_key
WHERE a.date_key = (
    SELECT MAX(date_key)
    FROM fact_aum
)
GROUP BY
    a.fund_house,
    d.full_date
ORDER BY total_aum_crore DESC
LIMIT 5;


-- ============================================================
-- QUERY 2: Average NAV per Month
-- Objective: Calculate the average NAV and number of NAV
--            records for each month.
-- ============================================================

SELECT
    d.year,
    d.month,
    d.month_name,
    ROUND(AVG(n.nav), 4) AS average_nav,
    COUNT(n.nav_id) AS total_nav_records
FROM fact_nav n
JOIN dim_date d
    ON n.date_key = d.date_key
GROUP BY
    d.year,
    d.month,
    d.month_name
ORDER BY
    d.year,
    d.month;


-- ============================================================
-- QUERY 3: Year-over-Year SIP Growth
-- Objective: Calculate annual SIP transaction totals and
--            year-over-year growth using the LAG function.
-- ============================================================

WITH yearly_sip AS (
    SELECT
        d.year,
        SUM(t.amount_inr) AS total_sip_amount
    FROM fact_transactions t
    JOIN dim_date d
        ON t.date_key = d.date_key
    WHERE LOWER(t.transaction_type) = 'sip'
    GROUP BY d.year
),

sip_growth AS (
    SELECT
        year,
        total_sip_amount,
        LAG(total_sip_amount) OVER (
            ORDER BY year
        ) AS previous_year_sip
    FROM yearly_sip
)

SELECT
    year,
    total_sip_amount,
    previous_year_sip,
    total_sip_amount - previous_year_sip AS absolute_growth,
    ROUND(
        (
            (total_sip_amount - previous_year_sip)
            * 100.0 / previous_year_sip
        ),
        2
    ) AS yoy_growth_pct
FROM sip_growth
ORDER BY year;


-- ============================================================
-- QUERY 4: State-wise Investor Transactions
-- Objective: Analyse transaction count, total transaction
--            amount and average transaction amount by state.
-- ============================================================

SELECT
    state,
    COUNT(transaction_id) AS total_transactions,
    SUM(amount_inr) AS total_transaction_amount,
    ROUND(AVG(amount_inr), 2) AS average_transaction_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transaction_amount DESC;


-- ============================================================
-- QUERY 5: Mutual Funds with Expense Ratio Below 1%
-- Objective: Identify schemes with a valid expense ratio
--            below 1 percent.
-- ============================================================

SELECT
    f.amfi_code,
    f.scheme_name,
    f.fund_house,
    f.category,
    f.plan,
    p.expense_ratio_pct,
    p.return_1yr_pct,
    p.return_3yr_pct
FROM dim_fund f
JOIN fact_performance p
    ON f.amfi_code = p.amfi_code
WHERE
    p.expense_ratio_pct < 1
    AND p.expense_ratio_valid = 1
ORDER BY p.expense_ratio_pct ASC;


-- ============================================================
-- QUERY 6: Top 10 Mutual Funds by 3-Year Returns
-- Objective: Identify the ten schemes with the highest
--            recorded three-year returns.
-- ============================================================

SELECT
    f.amfi_code,
    f.scheme_name,
    f.fund_house,
    f.category,
    p.return_3yr_pct,
    p.return_1yr_pct,
    p.expense_ratio_pct,
    p.risk_grade,
    p.sharpe_ratio
FROM dim_fund f
JOIN fact_performance p
    ON f.amfi_code = p.amfi_code
WHERE p.return_3yr_pct IS NOT NULL
ORDER BY p.return_3yr_pct DESC
LIMIT 10;


-- ============================================================
-- QUERY 7: Monthly Investor Transaction Trends
-- Objective: Analyse monthly transaction counts, total
--            transaction amounts and average amounts.
-- ============================================================

SELECT
    d.year,
    d.month,
    d.month_name,
    COUNT(t.transaction_id) AS total_transactions,
    SUM(t.amount_inr) AS total_transaction_amount,
    ROUND(AVG(t.amount_inr), 2) AS average_transaction_amount
FROM fact_transactions t
JOIN dim_date d
    ON t.date_key = d.date_key
GROUP BY
    d.year,
    d.month,
    d.month_name
ORDER BY
    d.year,
    d.month;


-- ============================================================
-- QUERY 8: Transaction Distribution by Transaction Type
-- Objective: Compare the number and value of transactions
--            across different transaction types.
-- ============================================================

SELECT
    transaction_type,
    COUNT(transaction_id) AS total_transactions,
    SUM(amount_inr) AS total_transaction_amount,
    ROUND(AVG(amount_inr), 2) AS average_transaction_amount
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_transaction_amount DESC;


-- ============================================================
-- QUERY 9: Top 10 Investors by Transaction Amount
-- Objective: Identify investors with the highest cumulative
--            transaction amounts.
-- ============================================================

SELECT
    investor_id,
    COUNT(transaction_id) AS total_transactions,
    SUM(amount_inr) AS total_transaction_amount,
    ROUND(AVG(amount_inr), 2) AS average_transaction_amount
FROM fact_transactions
GROUP BY investor_id
ORDER BY total_transaction_amount DESC
LIMIT 10;


-- ============================================================
-- QUERY 10: Fund Performance and Risk Comparison
-- Objective: Compare scheme returns, risk metrics and expense
--            ratios, prioritising Sharpe ratio.
-- ============================================================

SELECT
    f.scheme_name,
    f.fund_house,
    f.category,
    p.return_1yr_pct,
    p.return_3yr_pct,
    p.risk_grade,
    p.sharpe_ratio,
    p.std_dev_ann_pct,
    p.max_drawdown_pct,
    p.expense_ratio_pct
FROM dim_fund f
JOIN fact_performance p
    ON f.amfi_code = p.amfi_code
WHERE p.expense_ratio_valid = 1
ORDER BY
    p.sharpe_ratio DESC,
    p.return_3yr_pct DESC
LIMIT 15;


-- ============================================================
-- END OF ANALYTICAL SQL QUERIES
-- ============================================================