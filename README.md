# Retail Sales & Profitability Analysis

**Goal:** Ek retail business ki sales aur profit ka analysis karke batana ki kahan profit ja raha hai, kahan loss ho raha hai, aur discount ka asar kya hai.

**Tools:** SQL (SQLite syntax), Python (pandas, matplotlib), Power BI

## Key Questions
1. Overall sales, profit aur profit margin kya hai?
2. Kaunsi sub-categories loss mein hain?
3. Kaunsa region sabse achha perform kar raha hai?
4. Discount badhne par profit margin par kya asar padta hai?
5. Monthly sales aur profit ka trend kya hai?
6. Top customers kaun hain?
7. Shipping mode ka margin par kya asar hai?

## Project Structure
```
retail-sales-analysis/
├── data/                  # superstore.csv yahan rakhein (see data/README.md)
├── sql/analysis.sql       # 7 named business queries
├── python/analysis.py     # clean data, run SQL, save results and charts
├── results/               # query outputs (CSV), auto-generated
├── charts/                # PNG charts, auto-generated
├── powerbi/DAX_measures.md# DAX measures aur dashboard layout
└── requirements.txt
```

## How to Run
```bash
pip install -r requirements.txt
python python/analysis.py
```

## Key Findings
- **Overall:** Total sales 12.64M, profit 1.47M (margin 11.61%), 25,035 orders, 1,590 customers. Detail: results/01_kpi_overview.csv.
- **Loss-making sub-category:** Tables (Furniture) sales ka 757K hai lekin profit -64,083 (margin -8.46%). Ye sirf ek sub-category hai jo loss mein hai.
- **Top profit sub-categories:** Copiers (17.13%) aur Phones (12.70%) sabse zyada profit dete hain, lekin Copiers ka margin Paper (24.24%) se kam hai.
- **Discount impact (sabse important insight):** 0% discount par margin 25.32%, 1-10% par 17.23%, 11-20% par 9.86%, 21-30% par -5.53%, aur 31%+ par -51.27%. Yani 20% se upar discount par business loss mein jaata hai.
- **Best / worst region:** Canada (26.62%) aur North Asia (19.52%) best margin dete hain; Southeast Asia sirf 2.02% margin deta hai (sales 884K, profit sirf 17.8K).
- **Ship mode:** Sab ship modes ka margin lagbhag ek jaisa hai (11.37% se 11.75%), isliye ship mode profit ka driver nahi hai.

## Recommendations
1. Tables sub-category ka pricing aur cost review karein, kyunki is sub-category mein loss hai.
2. Discount approval threshold set karein: 20% se upar discount ke liye manager approval zaroori ho.
3. Southeast Asia region mein cost aur pricing check karein, kyunki sales bade hain lekin margin 2% hai.

## Dataset
Kaggle: "Global Superstore" / "Superstore Sales" (link apne hisaab se daalein)
