# Retail Sales & Profitability Analysis

**Goal:** Analyze retail business sales and profitability to identify profit drivers, loss-making segments, and the impact of discounts on margins.

**Tools:** SQL (SQLite syntax), Python (pandas, matplotlib), Power BI

## Key Questions
1. What are the overall sales, total profit, and profit margin?
2. Which sub-categories are operating at a loss?
3. Which region performs the best in terms of profit margins?
4. How does increasing discount levels affect profit margins?
5. What is the monthly trend of sales and profit?
6. Who are the top customers by profit?
7. What is the impact of shipping modes on margins?

## Project Structure
```
retail-sales-analysis/
├── data/                  # Place superstore.csv here (see data/README.md)
├── sql/analysis.sql       # 7 named business queries
├── python/analysis.py     # Clean data, run SQL, save results and charts
├── results/               # Query outputs (CSV), auto-generated
├── charts/                # PNG charts, auto-generated
├── powerbi/DAX_measures.md# DAX measures and dashboard layout
└── requirements.txt
```

## How to Run
```bash
pip install -r requirements.txt
python python/analysis.py
```

## Key Findings
- **Overall:** Total sales $12.64M, profit $1.47M (margin 11.61%), 25,035 orders, 1,590 customers. Details in: `results/01_kpi_overview.csv`.
- **Loss-making sub-category:** Tables (Furniture) generated $757K in sales but a net loss of -$64,083 (-8.46% margin). This is the only sub-category running at a loss.
- **Top profit sub-categories:** Copiers (17.13%) and Phones (12.70%) generate the highest profits, though Copiers have a lower margin than Paper (24.24%).
- **Discount impact (Critical insight):** 0% discount yields a 25.32% margin, 1-10% yields 17.23%, 11-20% yields 9.86%, 21-30% yields -5.53%, and 31%+ yields -51.27%. Discounts exceeding 20% severely erode profitability into a net loss.
- **Best / worst region:** Canada (26.62%) and North Asia (19.52%) deliver the highest margins; Southeast Asia yields only a 2.02% margin ($884K sales, $17.8K profit).
- **Ship mode:** All shipping modes maintain consistent margins (11.37% to 11.75%), indicating shipping mode is not a primary profit differentiator.

## Recommendations
1. Review pricing and cost structures for the Tables sub-category to address ongoing losses.
2. Implement discount approval thresholds: any discount above 20% should require managerial sign-off.
3. Audit operational costs and pricing in the Southeast Asia region, where high sales volume yields only a 2% margin.

## Dataset
Kaggle: "Global Superstore" / "Superstore Sales"

