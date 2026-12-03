# Inventory Allocation, Forecasting & Replenishment Planning - Methodology

> **All data, stores, suppliers and results are FICTIONAL (portfolio simulation).** This is not a production system and does not represent any employer's operations.

Workbook: `Inventory_Allocation_Forecasting_Planning.xlsx` (the full parameter table, definitions, limitations and 22 live validation checks are also on its *Methodology & Assumptions* sheet).

## 1. Relationship to the v1 workbook
Reused from v1 (`Inventory_Health_Replenishment_Analysis.xlsx`): 20 stores, 50 SKUs, 5 brands, 6 categories, unit costs, base demand profile, store/SKU scenario biases (hot SKUs, stock-poor stores, overstock-prone SKUs), the five health classes, the safety-stock / reorder-point / target-stock formulas.
Changed: demand basis (30-day average -> validated forecast); lead time split into RDC-to-store transit and supplier lead time; the inventory snapshot was **regenerated** (v1 stock values are not carried over one-to-one) so that stockout/low/overstock mixes remain meaningful under the new logic.

## 2. Data (fictional)
| Table | Grain | Rows |
|---|---|---|
| Historical Sales | store x SKU x week (Dec-2025 to 22-Nov-2026) | 51,000 |
| Inventory Data | store x SKU snapshot (current, reserved, inbound) | 1,000 |
| RDC Inventory / Inbound POs | SKU / open PO | 50 / 14 |
| Master Data | 20 stores, 7 suppliers, 50 products (MOQ, case pack) | |
History contains category seasonality, SKU trends, promotion spikes, intermittent and dormant items. The final month's level is anchored to v1's 30-day sales.

## 3. Forecasting
* Weekly sales -> calendar months (week assigned by its Monday) -> **average daily rate** (units / days covered) to neutralise 4- vs 5-week months.
* Methods: 3-month moving average, weighted moving average (0.5/0.3/0.2), simple exponential smoothing (alpha 0.3, fixed, not tuned). These are statistical smoothing methods, **not machine learning**.
* Validation: rolling one-step-ahead for months 7-12; each forecast uses only earlier months (no leakage). 6 origins x 1,000 store-SKUs = 6,000 cells/method.
* Metrics (network, units/store-SKU-month): 

| Method | MAE | RMSE | WAPE | MAPE (non-zero) | Bias |
|---|---|---|---|---|---|
| Moving average | 6.25 | 10.55 | 16.9% | 29.9% | -2.8% |
| Weighted MA | 6.18 | 10.42 | 16.7% | 29.8% | -3.2% |
| **Exponential smoothing** | **5.95** | **10.07** | **16.1%** | 29.6% | -0.9% |

* **Selected: exponential smoothing (lowest WAPE).** The margin is small (about 0.6-0.8 WAPE points); a different seed, alpha or window could change the winner. No improvement over any prior process is claimed.
* Horizon: latest rate held flat for 1-3 months (default Dec-26 to Feb-27, 90 days). Items with no sales in 3 months get a forecast of 0.
* Limitations: no seasonality/trend, no Croston-type method for intermittent items, assumed CV for safety stock.

## 4. Inventory position and health
Physical = current stock; Available = current - reserved; Projected = available + inbound. Safety stock = ROUNDUP(Z x CV x demand x SQRT(transit days)); ROP = demand x transit + SS; Target = demand x (transit + 14) + SS. Class order: Non-moving (no sales 3M, stock>0) -> Critical (projected = 0 or cover < 2 days) -> Low (< ROP) -> Overstock (cover > 90 days) -> Healthy. Stockout Rate = positions with forecast demand and zero available stock / all positions.

## 5. Allocation (how RDC stock is distributed)
1. Need = target - projected position for Critical/Low positions only.
2. Priority score = 100 x (0.55 x urgency + 0.25 x demand share within the SKU + 0.20 x store tier A/B/C = 1.0/0.6/0.3).
3. Within each SKU, rank stores by score; **phase 1** fills need up to the reorder point in rank order, **phase 2** fills toward target with what is left.
4. Per SKU, cumulative-need formulas guarantee allocation <= RDC available (on-hand - reserved); a live check tests every SKU.
Trade-off: scarce stock goes first to the highest-priority stores, so low-ranked stores may receive nothing until new stock arrives.

## 6. Store replenishment vs supplier purchasing
* **Store replenishment (RDC -> store)**: trigger Critical/Low; qty = target - projected; stockout date = date + available/demand; suggested date = when position reaches ROP (today if already triggered).
* **Purchasing (supplier -> RDC, network)**: projected available = (RDC available - allocated) + store usable stock (capped at store target) + open POs; reserved RDC stock excluded and allocated stock counted once. Buy only if projected <= network ROP (demand x supplier LT + SS); qty = demand x (LT + 30 days) + SS - projected, raised to MOQ and rounded up to case packs. Purchase date = max(today, reorder date); arrival = purchase date + supplier lead time. P1 when network cover < lead time.

## 7. Headline results of the simulation (planning date 23-Nov-2026)
23,566 units / IDR 34.0 Bn inventory; 96 Critical, 153 Low, 87 Overstock, 44 Non-moving positions; shelf stockout rate 5.0%; allocation 5,058 of 6,173 needed units (81.9%) with 10 RDC-constrained SKUs; 15 SKUs to purchase (13,223 units, IDR 23.3 Bn). These are properties of the simulated data only.

## 8. Reconciliation
The *Reconciliation* sheet compares 20 live Excel measures with an independent Python recomputation from the raw tables (all match), and has an input column for the matching Power BI card values.
