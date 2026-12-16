import pandas as pd
import sqlite3
from pathlib import Path

# Directories
CLEAN_DIR = Path("data/clean")
DB_DIR = Path("database")

DB_DIR.mkdir(parents=True, exist_ok=True)

DB_PATH = DB_DIR / "employee_attrition.db"

# Load cleaned datasets
employees = pd.read_csv(CLEAN_DIR / "employees_clean.csv")
performance = pd.read_csv(CLEAN_DIR / "performance_clean.csv")
attendance = pd.read_csv(CLEAN_DIR / "attendance_clean.csv")

print("Datasets loaded successfully!")

# Verify EmployeeID relationships
employee_ids = set(employees["EmployeeID"])

assert employee_ids == set(performance["EmployeeID"]), \
    "Employee and Performance IDs do not match!"

assert employee_ids == set(attendance["EmployeeID"]), \
    "Employee and Attendance IDs do not match!"

print("EmployeeID relationships verified!")

# Connect to SQLite
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

# Create Employees table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Employees (
    EmployeeID INTEGER PRIMARY KEY,
    Age INTEGER,
    Gender TEXT,
    Department TEXT,
    JobRole TEXT,
    MonthlyIncome REAL,
    YearsAtCompany INTEGER,
    TotalWorkingYears INTEGER,
    Attrition TEXT
)
""")

# Create Performance table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Performance (
    EmployeeID INTEGER PRIMARY KEY,
    JobSatisfaction INTEGER,
    WorkLifeBalance INTEGER,
    PerformanceRating INTEGER,
    EnvironmentSatisfaction INTEGER,
    FOREIGN KEY (EmployeeID) REFERENCES Employees(EmployeeID)
)
""")

# Create Attendance table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Attendance (
    EmployeeID INTEGER PRIMARY KEY,
    OverTime TEXT,
    WorkHoursPerWeek INTEGER,
    AbsentDays INTEGER,
    FOREIGN KEY (EmployeeID) REFERENCES Employees(EmployeeID)
)
""")

# Insert employee records
employees.to_sql(
    "Employees",
    conn,
    if_exists="append",
    index=False
)

# Insert performance records
performance.to_sql(
    "Performance",
    conn,
    if_exists="append",
    index=False
)

# Insert attendance records
attendance.to_sql(
    "Attendance",
    conn,
    if_exists="append",
    index=False
)

# Create indexes
cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_employee_department
ON Employees(Department)
""")

cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_employee_attrition
ON Employees(Attrition)
""")

conn.commit()

# Verify database
print("\n========== DATABASE SUMMARY ==========")

for table in ["Employees", "Performance", "Attendance"]:
    count = cursor.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    print(f"{table}: {count} records")

# Verify foreign key integrity
foreign_key_errors = []

for table in ["Performance", "Attendance"]:
    errors = cursor.execute(
        f"PRAGMA foreign_key_check({table})"
    ).fetchall()

    foreign_key_errors.extend(errors)

print("\nForeign Key Errors:", len(foreign_key_errors))

print("\nDatabase created successfully!")
print("Database Location:", DB_PATH)

conn.close()
