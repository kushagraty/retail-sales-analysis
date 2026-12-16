-- ============================================================
-- Retail Sales & Profitability Analysis (SQLite syntax)
-- Dataset: Kaggle "Global Superstore" / "Superstore Sales"
-- Each query is named with a "-- name:" marker; the Python
-- script runs them one by one and saves each result to CSV.
-- ============================================================

-- name: 01_kpi_overview
SELECT
  ROUND(SUM(Sales), 2)                        AS total_sales,
  ROUND(SUM(Profit), 2)                       AS total_profit,
  ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2)  AS profit_margin_pct,
  COUNT(DISTINCT "Order ID")                  AS total_orders,
  COUNT(DISTINCT "Customer ID")               AS total_customers
FROM superstore;

-- name: 02_category_subcategory
SELECT
  Category,
  "Sub-Category",
  ROUND(SUM(Sales), 2)                        AS sales,
  ROUND(SUM(Profit), 2)                       AS profit,
  ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2)  AS margin_pct
FROM superstore
GROUP BY Category, "Sub-Category"
ORDER BY profit ASC;

-- name: 03_region_performance
SELECT
  Region,
  ROUND(SUM(Sales), 2)                        AS sales,
  ROUND(SUM(Profit), 2)                       AS profit,
  ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2)  AS margin_pct
FROM superstore
GROUP BY Region
ORDER BY sales DESC;

-- name: 04_discount_band_impact
SELECT
  CASE
    WHEN Discount = 0         THEN '0%'
    WHEN Discount <= 0.10     THEN '1-10%'
    WHEN Discount <= 0.20     THEN '11-20%'
    WHEN Discount <= 0.30     THEN '21-30%'
    ELSE '31%+'
  END AS discount_band,
  COUNT(*)                                    AS line_items,
  ROUND(AVG(Profit), 2)                       AS avg_profit_per_line,
  ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2)  AS margin_pct
FROM superstore
GROUP BY discount_band
ORDER BY MIN(Discount);

-- name: 05_monthly_trend
SELECT
  strftime('%Y-%m', "Order Date")             AS month,
  ROUND(SUM(Sales), 2)                        AS sales,
  ROUND(SUM(Profit), 2)                       AS profit
FROM superstore
GROUP BY month
ORDER BY month;

-- name: 06_top10_customers
SELECT
  "Customer Name",
  ROUND(SUM(Sales), 2)                        AS sales,
  ROUND(SUM(Profit), 2)                       AS profit
FROM superstore
GROUP BY "Customer Name"
ORDER BY profit DESC
LIMIT 10;

-- name: 07_ship_mode_margin
SELECT
  "Ship Mode",
  COUNT(DISTINCT "Order ID")                  AS orders,
  ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2)  AS margin_pct
FROM superstore
GROUP BY "Ship Mode"
ORDER BY margin_pct DESC;
