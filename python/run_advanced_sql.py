import sqlite3
import pandas as pd
import re
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# File paths
DB_PATH = BASE_DIR / "database" / "employee_attrition.db"
SQL_PATH = BASE_DIR / "sql" / "advanced_analysis.sql"

# Save results directly inside SQL folder
OUTPUT_DIR = BASE_DIR / "sql" / "results"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Read SQL queries
sql_content = SQL_PATH.read_text(encoding="utf-8-sig")
sql_content = re.sub(r"--.*", "", sql_content)

queries = [q.strip() for q in sql_content.split(";") if q.strip()]

conn = sqlite3.connect(DB_PATH)

try:
    for i, query in enumerate(queries, start=1):

        df = pd.read_sql_query(query, conn)

        output_file = OUTPUT_DIR / f"query_{i}.csv"
        df.to_csv(output_file, index=False)

        print(f"\nQUERY {i}")
        print(df.to_string(index=False))
        print(f"Saved: {output_file}")

    print(f"\nSUCCESS: {len(queries)} SQL queries executed.")

finally:
    conn.close()