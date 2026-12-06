# Sahulat Data Cleaning Pipeline — FemHack 2026

**Author:** Anum Hanif  
**Track:** Data Cleaning Track (FemHack 2026)  
**Repository:** `FEMHACK26-AnumHanif-831276`  
**Live Streamlit App:** [https://sahulat-data-cleaning-and-insights-dashboard.streamlit.app](https://sahulat-data-cleaning-and-insights-dashboard.streamlit.app)

---

## Overview

This project cleans and standardizes three messy **Sahulat** CSV datasets—customers, bookings, and payments—before downstream analysis, visualization, and reporting. It includes step-by-step data cleaning, before-and-after row/issue tracking, three visual insights, defensive error handling with test cases, a pipeline flowchart, a 5-content-slide presentation deck (`Sahulat Data Cleaning Pipeline`), and an interactive Streamlit dashboard (`app.py`).

---

## Raw Datasets & Data Quality Issues Identified

* **Customers (`customers_messy.csv`):** 1,225 rows, 9 columns (`customer_id`, `full_name`, `gender`, `email`, `phone`, `area`, `city`, `signup_date`, `preferred_language`) — 24 exact duplicate rows, 42 missing `email` values, inconsistent area names, mixed city casing (e.g., `KHI` vs. `Karachi`), and mixed date formats.
* **Bookings (`bookings_messy.csv`):** 8,133 rows, 10 columns (`booking_id`, `customer_id`, `provider_id`, `service_id`, `area`, `booked_at`, `scheduled_for`, `status`, `quoted_price_pkr`, `channel`) — 60 exact duplicate rows, inconsistent area names and status labels, mixed date formats, and 179 missing, text/currency-formatted, or out-of-range prices (`<= 0` or `> 100,000` PKR, including 149 missing `quoted_price_pkr` entries).
* **Payments (`payments_messy.csv`):** 5,088 rows, 6 columns (`payment_id`, `booking_id`, `method`, `amount_pkr`, `paid_at`, `is_flagged_fraud`) — 0 exact duplicates, inconsistent payment method casing/spacing (e.g., `jazz cash` vs. `JazzCash`), `PKR` prefixes/commas/spaces, mixed `paid_at` timestamps, and 1 out-of-range amount (`<= 0` or `> 100,000` PKR).

---

## Cleaning Pipeline & Before vs. After Summary

1. **Safe Loading (`load_csv_safe`):** Checks file existence, handles empty DataFrames, and catches read/parse exceptions without crashing.
2. **Deduplication:** Removes exact duplicate rows while recording row counts after each stage.
3. **Text & Category Standardization:** Normalizes Karachi area names (e.g., `Gulistan-e-Johar`, `Gulshan-e-Iqbal`, `DHA`, `Korangi`, `Clifton`, `North Nazimabad`, `Saddar`, `PECHS`), unifies `KHI` / `khi` to `Karachi`, standardizes booking statuses (`Completed`, `Pending`, `In Progress`, `Cancelled`, `No-show`), and merges payment method variants (`JazzCash`, `Easypaisa`, `Card`, `Cash on Service`, `Raast`, `Sahulat Wallet`).
4. **Date Parsing:** Converts `signup_date`, `booked_at`, `scheduled_for`, and `paid_at` using `pd.to_datetime(..., format="mixed", errors="coerce")`.
5. **Price & Payment Amount Cleaning:** Strips `PKR`, commas, and whitespace, coerces numeric values, filters out values `<= 0` or `> 100,000` to `NaN`, and imputes invalid/missing entries using the valid series median.

| Dataset | Raw Rows | Cleaned Rows | Exact Duplicates Removed | Prices / Amounts Fixed | Output File |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Customers** | 1,225 | 1,201 | 24 | 0 | `cleaned_data/customers_cleaned.csv` |
| **Bookings** | 8,133 | 8,073 | 60 | 179 | `cleaned_data/bookings_cleaned.csv` |
| **Payments** | 5,088 | 5,088 | 0 | 1 | `cleaned_data/payments_cleaned.csv` |

---

## Key Insights from Cleaned Data

* **Top Karachi Areas by Bookings (`charts/chart1_top_areas.png`):** Korangi leads with **799** bookings, followed closely by Gulistan-e-Johar (**714**) and DHA (**705**).
* **Payments by Standardized Method (`charts/chart2_payment_methods.png`):** JazzCash (**880**) and Easypaisa (**870**) edge out other payment methods once spelling, spacing, and casing variants are merged.
* **Distribution of Cleaned Payment Amounts (`charts/chart3_payment_amounts.png`):** Payment amounts are right-skewed with a median of **PKR 3,610** and a mean of **PKR 4,853.48**.

---

## Error Handling & Test Cases

* **`load_csv_safe(filepath)`:** Guards CSV loading with `try/except`, file existence checks (`os.path.exists`), and empty DataFrame checks.
* **`clean_amount_series(series, min_val=0, max_val=100000)`:** Rejects `None` inputs, handles empty series cleanly, strips `PKR`/commas/spaces, enforces `(min_val, max_val]`, raises a clear `ValueError` if no valid positive numbers exist to compute a median, and fills invalid/out-of-range entries with the valid median.

| Case Type | Input Scenario | Behavior & Verified Outcome |
| :--- | :--- | :--- |
| **Normal** | Valid numeric values and standard `PKR` strings (`["1500", "PKR 2,500", 3000, 4000]`) | Returns exact expected floats: `[1500.0, 2500.0, 3000.0, 4000.0]` |
| **Invalid** | Non-numeric or all-invalid entries (`["abc", "N/A", "invalid", None]`) | Raises a clear `ValueError` safely (`No valid positive numbers found to compute median.`) |
| **Edge** | Whitespace, lowercase `pkr`, `0`, negative numbers, `> 100,000`, and empty series | Replaces out-of-range/zero/negative values with the valid median (`3000.0`) and returns an empty `float64` series for empty input |

---

## Project Structure & Deliverables

* `sahulat_cleaning.ipynb` — Step-by-step cleaning notebook, summary table, chart generation (`charts/chart1_top_areas.png`, `charts/chart2_payment_methods.png`, `charts/chart3_payment_amounts.png`), `clean_amount_series` test cases, and pipeline flowchart (`charts/flowchart.png`).
* `cleaned_data/` — Exported datasets (`customers_cleaned.csv`, `bookings_cleaned.csv`, `payments_cleaned.csv`).
* `charts/` — Saved visualizations (`chart1_top_areas.png`, `chart2_payment_methods.png`, `chart3_payment_amounts.png`, and `flowchart.png`).
* `app.py` — Interactive Streamlit dashboard ([Live App](https://sahulat-data-cleaning-and-insights-dashboard.streamlit.app)) displaying KPI metrics, before-and-after cleaning summary, all three charts with insights, row-limited data previews, and CSV download buttons.
* `Sahulat Data Cleaning Pipeline.pptx` (and exported PDF) — Presentation deck covering raw data overview, pipeline & flowchart, cleaning summary, key insights, error handling/test cases, and live app.