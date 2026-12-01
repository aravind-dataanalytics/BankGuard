# 🏦 BankGuard – Banking Transaction Risk Monitor

A Streamlit dashboard that reads banking transaction data from a CSV file, applies rule-based risk checks, and flags suspicious transactions with a clear reason.

> Educational demo using sample data. Not connected to any real bank or payment system.

## Features
- Upload a transaction CSV (or use the bundled sample data)
- KPI cards: total transactions, total amount, flagged, high risk
- Risk distribution chart (High / Medium / Low)
- Flagged transactions table with a **Risk Reason** column
- Download the analyzed report as CSV

## Risk Rules (demo only)
| Rule | Result |
|------|--------|
| Amount ≥ ₹25,000 | Medium |
| Transfer ≥ ₹15,000 | Medium |
| Failed / declined transaction | Medium |
| Amount ≥ ₹50,000, or 2+ rules together | High |

These are illustrative thresholds, not real bank fraud criteria.

## Tech Stack
Python, Pandas, Streamlit, Altair

## CSV Format
Required columns: `Transaction ID`, `Customer ID`, `Transaction Type`, `Amount`, `Status`

## How to Run
```bash
pip install -r requirements.txt
streamlit run app.py
```
On Windows you can also double-click `run_bankguard.bat`.

## Screenshots
![Dashboard](dashboard.png)

## Future Improvements
- Machine-learning anomaly detection (Isolation Forest)
- Customer-wise behaviour profiling
- Database integration (SQL)
- Java Spring Boot backend version

## Authors
Jayaraman.S (411723104021), Aravind.S (411723104007)
