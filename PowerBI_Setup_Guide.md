# Power BI Setup Guide

## Important - what was and was not delivered
**No `.pbix` file was created.** Power BI Desktop is not available in the authoring environment, so a report could not be built or tested there. Delivered instead: CSV source tables, Power Query M scripts, DAX measures, a theme, a model description and page specifications. The DAX and M were **not executed** in Power BI Desktop; expect to fix small issues on first load and use the reconciliation table to verify results.

## Steps (Power BI Desktop, Windows)
1. Copy the `PowerBI_Package` folder somewhere local, e.g. `C:\Inventory_Planning\`.
2. **Home > Transform data > Manage parameters > New**: Name `DataFolder`, Type Text, value `C:\Inventory_Planning\data\` (trailing backslash).
3. For each file in `power_query\*.pq` (or paste `All_Queries.m.txt` sections): **New Source > Blank Query > Advanced Editor**, paste, name the query exactly as the file (e.g. `FactSales`). Load all 12 queries (`ExpectedMeasures.csv` is for checking only).
4. **Close & Apply.** In **Model view** create the relationships in `Data_Model_Documentation.md` (one-to-many, single direction). Mark `DimDate` as date table (Table tools > Mark as date table > Date). Hide key columns if you wish; set sort-by for DimDate[Month Name] by [Month Number].
5. **Home > Enter data**: create an empty table `_Measures`; add each measure from `dax\Measures.dax.txt` (New measure). Set formats: values/currency `#,0`, rates `0.0%`, DOC `0.0`.
6. **View > Themes > Browse for themes** and select `theme\Inventory_Planning_Theme.json`.
7. Build the four pages from `Report_Page_Specifications.md` (slicers, visuals, conditional formatting).
8. **Verify:** put the cards on a page, then enter their values in the Excel *Reconciliation* sheet column G. Column H shows Match / Mismatch against the independent recomputation (e.g. Total Inventory Units 23,566; Forecast Demand 118,304; Recommended Purchase Qty 13,223).
9. Refresh: change `DataFolder` to point at a new export; no other change needed.

## Troubleshooting
* Date columns blank: the M uses culture `en-US`; dates are ISO `yyyy-mm-dd`.
* Relationship ambiguity on Supplier ID: keep one active path per fact (see model doc).
* A measure differs from Excel: compare against `ExpectedMeasures.csv`; Excel is the calculation layer, so fix the DAX, not the data.
