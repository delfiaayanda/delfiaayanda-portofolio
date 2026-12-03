# Report Page Specifications (build in Power BI Desktop) - FICTIONAL DATA
Canvas 16:9 (1280x720), theme `Inventory_Planning_Theme.json`, Arial, navy #1F3A5F header band. Status colours: Critical #B42318, Low #E8A33D, Healthy #3A9D6B, Overstock #3B73B9, Non-moving #98A2B3. Page navigation buttons at top; "Fictional data" footer text on every page.

## Page 1 - Executive Supply Chain Overview
* Cards (8): [Total Inventory Value], [Total Inventory Units], [Forecast Demand Horizon], [Stockout Rate], [Average DOC], [Stores Requiring Allocation] (title "Allocation requirements"), [SKUs Requiring Replenishment], [Estimated Purchase Value].
* Donut: Health Class by [Positions] (legend order Critical, Low, Healthy, Overstock, Non-moving).
* Line: DimDate[Month Start] axis; [Actual Units], [Selected Forecast Units]; drill DimDate hierarchy Year > Month.
* Clustered bar: DimProduct[Category] x [Total Inventory Value].
* Stacked column: DimStore[Region] x [Positions Critical], [Positions Low] (inventory risk by region); drill Region > City > Store.
* Replenishment overview: clustered column by Category of [Store Need Units], [Recommended Allocation], [Recommended Purchase Qty] (from FactPurchase via DimProduct).
* Slicers: Region, Category, Brand. All visuals cross-filter.

## Page 2 - Demand Forecasting & Analysis
* Slicers: DimDate[Date] (between), Brand, Category, Region, Store, SKU.
* Line (hist vs forecast): month axis, [Actual Units], [Selected Forecast Units]; add [MA/WMA/SES Forecast Units] as toggle via field parameter.
* Bar: forecast by SKU ([Forecast Demand Horizon]); column: forecast by Category; map or bar: forecast by Region/Store.
* Table: Method, MAE, RMSE, WAPE, MAPE, Bias from ForecastAccuracy (highlight Selected = Yes); card [Selected WAPE] (slicer-responsive) beside [Selected Method WAPE].
* Footnote text: "Statistical smoothing methods, flat forecast, no seasonality; WAPE is the selection metric."

## Page 3 - Inventory Allocation
* Cards: [RDC Available Stock], [Store Need Units], [Recommended Allocation], [Allocation Fill Rate], [Unfilled Need].
* Bar: [Recommended Allocation] by Region; bar: by Store (Top N 10 filter); column: [Stockout Exposure Rate] by Store; bar: [Average DOC] by Store.
* Detail table (FactStoreSKU filtered to Recommended Allocation Qty > 0): Store, Product, Health Class, Total Need, Recommended Allocation Qty, Priority Score, SKU Rank, Projected DOC After Allocation, Allocation Status, Allocation Reason. Conditional formatting: Health Class by font colour; Allocation Status background (Fully = green, Partially = amber); data bars on Priority Score.
* Slicers: Region, Store Class, Category, Allocation Status.

## Page 4 - Replenishment & Purchasing
* Scatter or bar: reorder-point monitoring - FactPurchase [Projected Available Inventory] vs [Reorder Point] by SKU; table "Products below reorder point" (Purchase Trigger = Yes).
* Timeline: Est Stockout Date vs Expected Arrival Date by SKU (clustered bar by date or table with icons for P1).
* Supplier lead time analysis: bar of DimSupplier[Lead Time (Days)] and [Estimated Purchase Value] by supplier.
* Cards: [Recommended Purchase Qty], [Estimated Purchase Value], [SKUs To Purchase], [P1 Purchases].
* Detail table: SKU, Product, Supplier, Network DOC, Net Procurement Requirement, MOQ and Case Pack Adjustment, Recommended Purchase Qty, Est Purchase Cost, Suggested Purchase Date, Expected Arrival Date, Purchasing Priority (P1 red, P2 amber, P3 blue).
* Slicers: Supplier, Category, Purchasing Priority.
