# Data Model Documentation (star schema) - FICTIONAL DATA

## Tables (CSV files in `PowerBI_Package/data/`)
| Table | Type | Grain / key | Rows |
|---|---|---|---|
| DimDate | Dimension | Date (2025-12-01 to 2027-02-28) | 455 |
| DimStore | Dimension | Store ID | 20 |
| DimProduct | Dimension | SKU Code (Brand, Category, Unit Cost, Supplier ID, MOQ, Case Pack) | 50 |
| DimSupplier | Dimension | Supplier ID (Lead Time (Days), Min Order Value, Order Constraints) | 7 |
| FactSales | Fact | Sales Date x Store ID x SKU Code (weekly) | 51,000 |
| FactForecastMonthly | Fact | Month Start x Store ID x SKU Code; Actual / MA / WMA / SES / Selected units; Record Type = Actual, Validation, Forecast | 15,000 |
| FactStoreSKU | Fact | Store ID x SKU Code (inventory, forecast, health, allocation, store replenishment) | 1,000 |
| FactRDC | Fact | SKU Code (RDC on-hand, reserved, available) | 50 |
| FactInboundPO | Fact | PO Number (SKU, supplier, qty, ETA) | 14 |
| FactPurchase | Fact | SKU Code (purchasing plan) | 50 |
| ForecastAccuracy | Aggregate | Method (MAE, RMSE, WAPE, MAPE, Bias, Selected) | 3 |
| Parameters | Helper | Parameter | 5 |
| ExpectedMeasures | Helper (not loaded) | Measure key | 20 |

Category and Brand live in DimProduct (removed from the fact table to keep a star schema). RDC stock is a separate per-SKU table instead of being repeated on every store row.

## Relationships (all one-to-many, single direction from dimension to fact)
| From (one) | To (many) |
|---|---|
| DimStore[Store ID] | FactSales, FactForecastMonthly, FactStoreSKU |
| DimProduct[SKU Code] | FactSales, FactForecastMonthly, FactStoreSKU, FactRDC, FactInboundPO, FactPurchase |
| DimSupplier[Supplier ID] | DimProduct[Supplier ID], FactInboundPO[Supplier ID], FactPurchase[Supplier ID] |
| DimDate[Date] | FactSales[Sales Date], FactForecastMonthly[Month Start] |
FactStoreSKU has a snapshot date but is not related to DimDate (single snapshot). DimSupplier -> DimProduct chaining gives a snowflake link; if the three Supplier ID relationships create ambiguity, keep DimSupplier -> DimProduct active and relate FactPurchase/FactInboundPO to DimSupplier as inactive or use DimProduct-based filtering. No many-to-many relationships are required. Mark DimDate as the date table.

## Column conventions
Measures in `dax/Measures.dax.txt` use these exact column names. Health Class values: Critical, Low, Healthy, Overstock, Non-moving. Shelf Stockout / Replenishment Trigger: Yes/No. Purchasing Priority: P1 - Urgent, P2 - High, P3 - Standard, Monitor, No purchase needed.

## Consistency with Excel
Calculated columns (forecast, health class, allocation, purchase quantities) are exported from the recalculated Excel engine so both tools share one calculation layer; DAX defines the KPIs and aggregations. `data/ExpectedMeasures.csv` and the Excel *Reconciliation* sheet list the value each Power BI measure must return.
