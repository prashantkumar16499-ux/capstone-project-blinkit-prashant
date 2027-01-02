# Quick-Commerce Delivery SLA Diagnostic

## Executive Context

Diagnosing 10-minute delivery SLA performance for Quick-Commerce operations (Blinkit scenario) in Mumbai and Bengaluru (2–29 Nov 2026). Synthetic dataset generated via `make_data.py`.

## Fixed Definitions & Assumptions

* Target Metric: On-time SLA = `delivery_minutes` ≤ 10
* Formula: `on-time delivered orders / delivered orders`
* Target: ≥ 90% per city
* Currency: INR (₹)
* Cancelled orders: Excluded from SLA denominator

## Repository Structure

* `README.md`
* `make_data.py`
* `clean.py`
* `pipeline.py`
* `analysis.py`
* `sql/` (SQL queries)
* `dashboard_spec.md`

## Key Outputs

* Data reconciliation summary
* SQL segmentation (time of day, dark-store cluster, city, product category)
* Top 3 bottleneck patterns
* Regional dashboard specification

