# Retail Management KPI Dashboard

## Purpose
Create a management KPI dashboard for a fictional retail practice dataset. This is not a real client engagement.

## Files
- `retail-sales-raw_original.csv` — preserved supplied source (525 records, 8 fields).
- `data-dictionary.csv` — supplied field definitions.
- `validation-template_original.csv` — untouched supplied test template.
- `retail-sales-working-cleaned.csv` — separate cleaned working dataset.
- `retail_kpi_dashboard.xlsx` — dashboard, filters, charts, cleaned data, reconciliation, validation and README tabs.
- `validation-template_completed.csv` — completed validation record.
- `validation_results.txt` — detailed expected/observed evidence.
- `rebuild_cleaned_data.py` — reproducible cleaning script.

## Tool and setup
Use Microsoft Excel or LibreOffice Calc to open `retail_kpi_dashboard.xlsx`. The dashboard uses Excel-compatible formulas and dropdown validation lists. Formula recalculation is set to automatic; allow formulas to recalculate when opening.

To rebuild the cleaned CSV:
```bash
python -m pip install pandas
python rebuild_cleaned_data.py
```
The workflow is local and does not connect to accounts, production systems, or external services.

## Dashboard use
On the `Dashboard` sheet, select Region in cell `B3` and Month in cell `E3`. Both filters include `All`. KPI cards and category comparison respond to both filters; the monthly trend responds to the selected region and displays the five-month period. The date range is shown at the top.

## KPI definitions
- Net sales: sum(quantity × unit_price) for valid, non-returned transactions.
- Gross profit: net sales less cost (quantity × unit_cost) for the same non-returned transactions.
- Gross margin: gross profit / net sales.
- Return rate: returned valid transactions / all valid transactions (transaction-count basis).

Returned transactions remain in the transaction count and return-rate denominator, but contribute zero sales and cost.

## Cleaning and assumptions
1. Remove exact duplicate rows, retaining the first occurrence.
2. Remove invalid/unparseable dates because they cannot be assigned to a month.
3. Remove rows with missing `unit_price` because sales cannot be calculated without it.
4. Trim whitespace and standardize region/category capitalization.
5. Preserve the original CSV unchanged; all transformations are applied to a separate working copy.
6. Currency was not specified in the input; `$` is a display placeholder only.

## Reconciliation
The workbook's `Reconciliation` sheet compares raw-to-clean row counts and calculates net sales, cost, gross profit, margin and return rate. The financial totals match the earlier Task 02 analysis workbook: net sales 699,180.00; cost 454,517.12; gross profit 244,662.88; margin 34.99%.

## Validation
Four tests are recorded:
- T01 normal calculation fixture;
- T02 empty input guard;
- T03 negative quantity constraint violation;
- T04 manual filtered subset for East / 2026-01, independently calculated from cleaned records.

T04 verifies the filtered data result independently. Open the workbook and select East and 2026-01 to compare the dashboard with the expected values in `validation_results.txt`.

## Limitations
The dataset is synthetic and covers January–May 2026 only. Return rate is transaction-count based. The Excel formulas and charts recalculate in a spreadsheet application; openpyxl does not calculate formula values itself. T04 is a manual independent calculation rather than automated UI testing.
