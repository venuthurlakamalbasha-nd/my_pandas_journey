# Sales Data Analysis

## Dataset
`sales.csv` (fictional sample data). Columns: Order_ID, Product, Category, Quantity, Price, Sales, Order_Date, Region.

## Tasks

1. Load the data
2. Remove duplicates
3. Recover missing Quantity, Price and Sales
4. Total revenue
5. Best-selling and top-revenue products
6. Category and region sales
7. Monthly sales
8. Export reports

## How to run

```bash
python sales_data_analysis.py
```

Reports are saved in the `output/` folder.

## Business insights

- Laptops bring 61.8% of revenue. Protect their stock and supply.
- Mice sell the most units (50) but give only 2.3% of revenue. Consider bundling them with laptops.
- Electronics is about 78% of revenue, so the business depends heavily on one category.
- South is the strongest region (about 41%). West is the weakest.
- April to June (723,500) was far higher than January to March (344,000). Six months of data cannot show a seasonal pattern.

## Assumptions and limits

A missing value is recovered only where Sales = Quantity x Price gives an exact answer. This assumes there are no discounts or taxes.

## Expected output

```text
Shape: (25, 8)
Missing values:
Order_ID      0
Product       0
Category      0
Quantity      1
Price         1
Sales         1
Order_Date    0
Region        0
dtype: int64
Duplicates removed: 1

Total revenue: 1,067,500

Products by revenue:
          units   revenue  share_percent
Product                                 
Laptop       12  660000.0           61.8
Monitor      14  168000.0           15.7
Chair        23  103500.0            9.7
Desk          9   63000.0            5.9
Keyboard     32   48000.0            4.5
Mouse        50   25000.0            2.3
Best-selling by units: Mouse
Top by revenue: Laptop

Category-wise sales:
Category
Electronics    828000.0
Furniture      166500.0
Accessories     73000.0
Name: Sales, dtype: float64

Region-wise revenue:
Region
South    437500.0
North    265000.0
East     189000.0
West     176000.0
Name: Sales, dtype: float64

Monthly sales:
             revenue  growth_percent
Order_Date                          
2026-01     184000.0             NaN
2026-02      96500.0           -47.6
2026-03      63500.0           -34.2
2026-04     268500.0           322.8
2026-05     166000.0           -38.2
2026-06     289000.0            74.1
```
