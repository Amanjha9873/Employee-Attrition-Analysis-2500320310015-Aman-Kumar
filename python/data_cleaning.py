import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
CLEAN_DIR = Path("data/clean")

CLEAN_DIR.mkdir(parents=True, exist_ok=True)

report = []

def log(message):
    print(message)
    report.append(message)


# EMPLOYEE DATA CLEANING

log("\n========== EMPLOYEE CLEANING ==========")

employees = pd.read_csv(RAW_DIR / "employees.csv")

log(f"Original records: {len(employees)}")

employees = employees.drop_duplicates(
    subset="EmployeeID",
    keep="first"
)

valid_ages = employees.loc[
    employees["Age"].between(18, 65), "Age"
]

employees.loc[
    ~employees["Age"].between(18, 65), "Age"
] = valid_ages.median()

employees["MonthlyIncome"] = employees["MonthlyIncome"].where(
    employees["MonthlyIncome"] > 0
)

employees["MonthlyIncome"] = employees["MonthlyIncome"].fillna(
    employees["MonthlyIncome"].median()
)

for col in ["Department", "Gender", "JobRole"]:
    employees[col] = employees[col].astype("string").str.strip().str.title()

employees.to_csv(CLEAN_DIR / "employees_clean.csv", index=False)

log(f"Clean employee records: {len(employees)}")


# PERFORMANCE DATA CLEANING

log("\n========== PERFORMANCE CLEANING ==========")

performance = pd.read_csv(RAW_DIR / "performance.csv")

rating_columns = [
    "JobSatisfaction",
    "WorkLifeBalance",
    "PerformanceRating",
    "EnvironmentSatisfaction"
]

for col in rating_columns:
    performance[col] = performance[col].where(
        performance[col].between(1, 4)
    )
    performance[col] = performance[col].fillna(
        performance[col].median()
    ).round().astype(int)

performance.to_csv(CLEAN_DIR / "performance_clean.csv", index=False)

log(f"Clean performance records: {len(performance)}")


# ATTENDANCE DATA CLEANING

log("\n========== ATTENDANCE CLEANING ==========")

attendance = pd.read_csv(RAW_DIR / "attendance.csv")

attendance["OverTime"] = (
    attendance["OverTime"]
    .astype("string")
    .str.strip()
    .str.title()
)

attendance.to_csv(CLEAN_DIR / "attendance_clean.csv", index=False)

log(f"Clean attendance records: {len(attendance)}")


# FINAL QUALITY CHECK

log("\n========== FINAL DATA QUALITY REPORT ==========")

datasets = {
    "Employees": employees,
    "Performance": performance,
    "Attendance": attendance
}

for name, df in datasets.items():
    log(f"\n{name}")
    log(f"Records: {len(df)}")
    log(f"Missing values: {df.isnull().sum().sum()}")
    log(f"Duplicate rows: {df.duplicated().sum()}")

with open(CLEAN_DIR / "data_quality_report.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(report))

print("\nDATA CLEANING COMPLETED SUCCESSFULLY!")
