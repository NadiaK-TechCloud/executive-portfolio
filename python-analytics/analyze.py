"""Synthetic-data KPI example for portfolio learning."""
import csv
from pathlib import Path

rows = list(csv.DictReader(Path(__file__).with_name("sample.csv").open()))
for row in rows:
    engagements = int(row["engagements"])
    sales = int(row["sales"])
    if sales > engagements:
        raise ValueError("Sales cannot exceed engagements")
    conversion = round(100 * sales / engagements, 2) if engagements else None
    print(row["rep"], conversion)

total_engagements = sum(int(row["engagements"]) for row in rows)
total_sales = sum(int(row["sales"]) for row in rows)
team_conversion = round(100 * total_sales / total_engagements, 2) if total_engagements else None
print("Team conversion:", team_conversion)
