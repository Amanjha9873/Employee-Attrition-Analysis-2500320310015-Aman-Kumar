import sqlite3
import pandas as pd
import re
from pathlib import Path

DB_PATH = "database/employee_attrition.db"
SQL_PATH = Path("sql/analysis.sql")

OUTPUT_DIR = Path("reports/sql_results")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(DB_PATH)

# Read SQL file
sql_content = SQL_PATH.read_text(encoding="utf-8-sig")

# Remove SQL comments
sql_content = re.sub(r"--.*", "", sql_content)

# Split queries
queries = [
    q.strip()
    for q in sql_content.split(";")
    if q.strip()
]

results_report = []

print("\n========== SQL BUSINESS ANALYSIS ==========")

for i, query in enumerate(queries, start=1):

    if not query.upper().startswith("SELECT"):
        continue

    df = pd.read_sql_query(query, conn)

    print(f"\nQUERY {i}")
    print("=" * 60)
    print(df.to_string(index=False))

    output_file = OUTPUT_DIR / f"query_{i}.csv"

    df.to_csv(output_file, index=False)

    results_report.append(
        f"\nQUERY {i}\n{df.to_string(index=False)}\n"
    )

conn.close()

# Save complete report
report_path = Path("reports/sql_analysis_report.txt")

report_path.write_text(
    "\n".join(results_report),
    encoding="utf-8"
)

print("\n==========================================")
print("SQL ANALYSIS COMPLETED SUCCESSFULLY!")
print(f"Total queries executed: {len(results_report)}")
print(f"Results saved: {OUTPUT_DIR}")
print(f"Report saved: {report_path}")
