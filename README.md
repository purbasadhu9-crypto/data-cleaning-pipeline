**# Lead Data Cleaning \& Audit Pipeline**



**Automated Python (Pandas) + CSV/Excel pipeline for CRM and Data Operations workflows. It cleans raw lead exports, normalizes phone numbers and dates, deduplicates records, and generates an audit log for traceability.**



**## Project Files**

**- `raw\_leads.csv` — Sample raw input dataset**

**- `clean\_data.py` — Data cleaning, validation, deduplication, and logging script**

**- `cleaned\_leads.csv` — Cleaned lead records (CSV)**

**- `cleaned\_leads.xlsx` — Cleaned lead records (Excel export)**

**- `audit\_log.txt` — Row-level transformation, validation, and deduplication log**



**## Cleaning \& Validation Rules**

**- \*\*Text normalization:\*\* Trims whitespace and standardizes casing (`full\_name`, `email`, `city`).**

**- \*\*Phone normalization:\*\* Extracts digits, removes Indian country/trunk prefixes (`+91`, leading `0`), keeps valid 10-digit numbers, and flags invalid entries.**

**- \*\*Date normalization:\*\* Parses mixed date formats into `YYYY-MM-DD` and flags invalid dates.**

**- \*\*Missing field checks:\*\* Logs missing `email` and `city` values with row references.**

**- \*\*Deduplication:\*\* Deduplicates by normalized `email` (falling back to `full\_name|phone` when email is empty), keeping the first occurrence.**



**## Latest Run Summary**

**- Removed \*\*1\*\* duplicate row**

**- Final rows: \*\*4\*\***

**- Flagged issues: 1 invalid phone (`12345`), 1 invalid date (`2026-13-40`), and missing `email` \& `city` on Row 5**



**## How to Run**

**```bash**

**pip install pandas openpyxl**

**python clean\_data.py**

