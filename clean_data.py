import re
import pandas as pd

df = pd.read_csv("raw_leads.csv", dtype=str).fillna("")
audit = []

# 1. Trim spaces & normalize casing
df["full_name"] = df["full_name"].str.strip().str.title()
df["email"] = df["email"].str.strip().str.lower()
df["city"] = df["city"].str.strip().str.title()

# 2. Phone normalization (Indian 10-digit check as sample rule)
valid_phones = []
for idx, raw_phone in enumerate(df["phone"], start=2):
    digits = re.sub(r"\D", "", raw_phone)
    if digits.startswith("91") and len(digits) == 12:
        digits = digits[2:]
    elif digits.startswith("0") and len(digits) == 11:
        digits = digits[1:]
    if len(digits) == 10:
        valid_phones.append(digits)
        if digits != raw_phone:
            audit.append(f"Row {idx}: phone normalized '{raw_phone}' -> '{digits}'")
    else:
        valid_phones.append("")
        audit.append(f"Row {idx}: invalid phone flagged -> '{raw_phone}'")
df["phone"] = valid_phones

# 3. Date normalization
parsed_dates = []
for idx, raw_date in enumerate(df["signup_date"], start=2):
    dt = pd.to_datetime(raw_date, errors="coerce", format="mixed")
    if pd.isna(dt):
        parsed_dates.append("")
        audit.append(f"Row {idx}: invalid date flagged -> '{raw_date}'")
    else:
        iso_date = dt.strftime("%Y-%m-%d")
        parsed_dates.append(iso_date)
        if iso_date != raw_date:
            audit.append(f"Row {idx}: date formatted '{raw_date}' -> '{iso_date}'")
df["signup_date"] = parsed_dates

# 4. Missing email/city audit
for idx, row in df.iterrows():
    r = idx + 2
    if not row["email"]:
        audit.append(f"Row {r}: missing email")
    if not row["city"]:
        audit.append(f"Row {r}: missing city")

# 5. Deduplication by email (fallback to name+phone if email blank)
before_rows = len(df)
df["_dedup_key"] = df.apply(
    lambda x: x["email"] if x["email"] else f"{x['full_name']}|{x['phone']}", axis=1
)
df = df.drop_duplicates(subset=["_dedup_key"], keep="first").drop(columns=["_dedup_key"])
removed_dupes = before_rows - len(df)
audit.append(f"Summary: removed {removed_dupes} duplicate row(s); final rows={len(df)}")

df.to_csv("cleaned_leads.csv", index=False)
df.to_excel("cleaned_leads.xlsx", index=False)

with open("audit_log.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(audit))

print("Done. Check cleaned_leads.csv, cleaned_leads.xlsx, and audit_log.txt")