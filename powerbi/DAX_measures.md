# Power BI Measures (table: superstore)

Dashboard file (.pbix) ko Power BI Desktop mein banayein. Neeche ke measures copy karke "New measure" mein paste karein.

```dax
Total Sales = SUM(superstore[Sales])

Total Profit = SUM(superstore[Profit])

Profit Margin % = DIVIDE([Total Profit], [Total Sales], 0)

Total Orders = DISTINCTCOUNT(superstore[Order ID])

Loss Items = CALCULATE(COUNTROWS(superstore), superstore[Profit] < 0)

Loss Share % = DIVIDE([Loss Items], COUNTROWS(superstore), 0)

Avg Profit per Order = DIVIDE([Total Profit], [Total Orders], 0)
```

## Page 1: Sales Overview
- Cards: Total Sales, Total Profit, Profit Margin %, Total Orders
- Line chart: Axis = Order Date (Month), Values = Total Sales, Total Profit
- Bar chart: Axis = Region, Values = Total Sales
- Slicers: Year, Region, Category

## Page 2: Profitability Deep Dive
- Bar chart: Axis = Sub-Category, Values = Total Profit. Conditional color: negative = red.
- Column chart: Axis = Discount band (calculated column), Values = Profit Margin %
- Table: Customer Name, Total Sales, Total Profit (Top 10 filter by Total Profit)
- Slicer: Category

### Discount band calculated column
```dax
Discount Band =
SWITCH(
    TRUE(),
    superstore[Discount] = 0, "0%",
    superstore[Discount] <= 0.10, "1-10%",
    superstore[Discount] <= 0.20, "11-20%",
    superstore[Discount] <= 0.30, "21-30%",
    "31%+"
)
```

Formatting: Profit Margin % ko Percentage format mein rakhein. Negative values ke liye conditional formatting red karein.
