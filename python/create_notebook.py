import json
from pathlib import Path

root = Path.cwd()

notebook_dir = root / "notebooks"
chart_dir = root / "visualization" / "notebook_charts"
report_dir = root / "reports" / "notebook_results"

notebook_dir.mkdir(parents=True, exist_ok=True)
chart_dir.mkdir(parents=True, exist_ok=True)
report_dir.mkdir(parents=True, exist_ok=True)

cells = []

def markdown(text):
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": text.splitlines(True)
    })

def code(text):
    cells.append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": text.splitlines(True)
    })

markdown("""# Employee Attrition Analysis

## HCL Data Analytics Project

### Project Objective
Analyze employee attrition using SQL, Python, Pandas, NumPy and data visualization.

### Key Areas
- Overall employee attrition
- Department-wise attrition
- Job role analysis
- Salary and income analysis
- Overtime analysis
- Job satisfaction
- Work-life balance
- Employee experience and tenure
- Business recommendations

**Data Source:** Existing project datasets and SQL query results.
""")

markdown("## 1. Import Libraries")

code("""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3
from pathlib import Path
import warnings

warnings.filterwarnings("ignore")

sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)

ROOT = Path.cwd()
CHART_DIR = ROOT / "visualization" / "notebook_charts"
REPORT_DIR = ROOT / "reports" / "notebook_results"

CHART_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

print("Libraries imported successfully!")
""")

markdown("## 2. Load Existing SQL Analysis Results")

code("""
SQL_DIR = ROOT / "sql" / "results"

sql_results = {}

for i in range(1, 11):
    file = SQL_DIR / f"query_{i}.csv"

    if file.exists():
        df = pd.read_csv(file)
        sql_results[f"query_{i}"] = df

        print(f"Query {i}: {df.shape}")
    else:
        print(f"Query {i}: File not found")

print("\\nTotal SQL result files loaded:", len(sql_results))
""")

markdown("## 3. Review All SQL Findings")

code("""
for name, df in sql_results.items():
    print("\\n" + "=" * 60)
    print(name.upper())
    print("=" * 60)
    display(df)
""")

markdown("## 4. Load Employee Dataset")

code("""
candidates = [
    ROOT / "data" / "clean" / "employees.csv",
    ROOT / "data" / "clean" / "employees_clean.csv",
    ROOT / "data" / "processed" / "employees.csv",
    ROOT / "data" / "raw" / "employees.csv"
]

employee_file = next((p for p in candidates if p.exists()), None)

if employee_file is None:
    raise FileNotFoundError(
        "Employee CSV not found. Check data/raw and data/clean."
    )

employees = pd.read_csv(employee_file)

print("Dataset:", employee_file)
print("Dataset Shape:", employees.shape)

display(employees.head())
""")

markdown("## 5. Data Quality Check")

code("""
print("Dataset Information:")
employees.info()

print("\\nMissing Values:")
display(employees.isnull().sum())

print("\\nDuplicate Rows:", employees.duplicated().sum())

print("\\nColumns:")
print(employees.columns.tolist())

id_col = next(
    (c for c in employees.columns
     if c.lower().replace("_", "") in ["employeeid", "employee_id"]),
    None
)

if id_col:
    print("Duplicate Employee IDs:", employees[id_col].duplicated().sum())
""")

markdown("## 6. Data Preparation")

code("""
# Remove duplicate employee records if an employee ID exists.
if id_col:
    employees = employees.drop_duplicates(subset=id_col).copy()

# Identify important columns.
def find_col(names):
    lookup = {c.lower().replace("_", "").replace(" ", ""): c
              for c in employees.columns}

    for name in names:
        key = name.lower().replace("_", "").replace(" ", "")
        if key in lookup:
            return lookup[key]

    return None

attrition_col = find_col(["Attrition"])
department_col = find_col(["Department"])
role_col = find_col(["JobRole"])
income_col = find_col(["MonthlyIncome", "Income"])
salary_col = find_col(["SalaryCategory", "Salary"])
overtime_col = find_col(["OverTime", "Overtime"])
satisfaction_col = find_col(["JobSatisfaction"])
worklife_col = find_col(["WorkLifeBalance"])
tenure_col = find_col(["YearsAtCompany", "Tenure"])
age_col = find_col(["Age"])

print("Identified Columns:")
for name, value in {
    "Attrition": attrition_col,
    "Department": department_col,
    "Job Role": role_col,
    "Income": income_col,
    "Salary": salary_col,
    "Overtime": overtime_col,
    "Satisfaction": satisfaction_col,
    "Work Life Balance": worklife_col,
    "Tenure": tenure_col
}.items():
    print(name, ":", value)
""")

markdown("## 7. Overall Attrition Analysis")

code("""
if attrition_col is None:
    raise ValueError("Attrition column not found.")

employees[attrition_col] = (
    employees[attrition_col].astype(str).str.strip().str.title()
)

total_employees = len(employees)
employees_left = (employees[attrition_col] == "Yes").sum()
employees_stayed = (employees[attrition_col] == "No").sum()

attrition_rate = employees_left / total_employees * 100

kpi = pd.DataFrame({
    "Metric": [
        "Total Employees",
        "Employees Left",
        "Employees Stayed",
        "Attrition Rate"
    ],
    "Value": [
        total_employees,
        employees_left,
        employees_stayed,
        round(attrition_rate, 2)
    ]
})

display(kpi)

plt.figure(figsize=(9, 5))
sns.barplot(data=kpi.iloc[:3], x="Metric", y="Value")

plt.title("Overall Employee Attrition KPIs")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(CHART_DIR / "overall_kpis.png", dpi=300)
plt.show()
""")

markdown("## 8. Department-wise Attrition")

code("""
def attrition_analysis(column):
    if column is None:
        print("Required column not found.")
        return None

    result = employees.groupby(column).agg(
        TotalEmployees=(attrition_col, "size"),
        EmployeesLeft=(attrition_col, lambda x: (x == "Yes").sum())
    ).reset_index()

    result["AttritionRate"] = (
        result["EmployeesLeft"] / result["TotalEmployees"] * 100
    ).round(2)

    return result.sort_values("AttritionRate", ascending=False)

department_result = attrition_analysis(department_col)

if department_result is not None:
    display(department_result)

    plt.figure(figsize=(10, 6))
    sns.barplot(data=department_result,
                x="AttritionRate",
                y=department_col)

    plt.title("Department-wise Attrition Rate")
    plt.xlabel("Attrition Rate (%)")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "department_analysis.png", dpi=300)
    plt.show()
""")

markdown("## 9. Job Role Analysis")

code("""
role_result = attrition_analysis(role_col)

if role_result is not None:
    display(role_result)

    plt.figure(figsize=(11, 6))
    sns.barplot(data=role_result,
                x="AttritionRate",
                y=role_col)

    plt.title("Attrition Rate by Job Role")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "jobrole_analysis.png", dpi=300)
    plt.show()
""")

markdown("## 10. Salary and Income Analysis")

code("""
if salary_col:
    salary_result = attrition_analysis(salary_col)
    display(salary_result)

elif income_col:
    employees["_IncomeCategory"] = pd.cut(
        employees[income_col],
        bins=[-np.inf, 50000, 100000, np.inf],
        labels=["Low", "Medium", "High"]
    )

    salary_result = attrition_analysis("_IncomeCategory")
    display(salary_result)

if income_col:
    income_result = employees.groupby(attrition_col)[income_col].mean()
    print("Average Monthly Income:")
    display(income_result)

    plt.figure(figsize=(8, 5))
    sns.barplot(x=income_result.index, y=income_result.values)
    plt.title("Average Monthly Income by Attrition")
    plt.ylabel("Average Monthly Income")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "income_analysis.png", dpi=300)
    plt.show()
""")

markdown("## 11. Overtime Analysis")

code("""
overtime_result = attrition_analysis(overtime_col)

if overtime_result is not None:
    display(overtime_result)

    plt.figure(figsize=(8, 5))
    sns.barplot(data=overtime_result,
                x=overtime_col,
                y="AttritionRate")

    plt.title("Overtime vs Employee Attrition")
    plt.ylabel("Attrition Rate (%)")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "overtime_analysis.png", dpi=300)
    plt.show()
""")

markdown("## 12. Job Satisfaction Analysis")

code("""
satisfaction_result = attrition_analysis(satisfaction_col)

if satisfaction_result is not None:
    display(satisfaction_result)

    plt.figure(figsize=(9, 5))
    sns.barplot(data=satisfaction_result,
                x=satisfaction_col,
                y="AttritionRate")

    plt.title("Job Satisfaction vs Attrition")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "satisfaction_analysis.png", dpi=300)
    plt.show()
""")

markdown("## 13. Work-Life Balance Analysis")

code("""
worklife_result = attrition_analysis(worklife_col)

if worklife_result is not None:
    display(worklife_result)

    plt.figure(figsize=(9, 5))
    sns.barplot(data=worklife_result,
                x=worklife_col,
                y="AttritionRate")

    plt.title("Work-Life Balance vs Attrition")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "worklife_analysis.png", dpi=300)
    plt.show()
""")

markdown("## 14. Employee Tenure Analysis")

code("""
tenure_result = attrition_analysis(tenure_col)

if tenure_result is not None:
    display(tenure_result)

    plt.figure(figsize=(10, 5))
    sns.barplot(data=tenure_result,
                x=tenure_col,
                y="AttritionRate")

    plt.title("Employee Tenure vs Attrition")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(CHART_DIR / "tenure_analysis.png", dpi=300)
    plt.show()
""")

markdown("## 15. Correlation Analysis")

code("""
numeric_data = employees.select_dtypes(include=np.number)

if not numeric_data.empty:
    plt.figure(figsize=(13, 9))

    sns.heatmap(
        numeric_data.corr(),
        annot=True,
        cmap="coolwarm",
        fmt=".2f"
    )

    plt.title("Employee Attributes Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "correlation_heatmap.png", dpi=300)
    plt.show()
""")

markdown("## 16. Final Business Insights")

code("""
print("=" * 60)
print("EMPLOYEE ATTRITION BUSINESS SUMMARY")
print("=" * 60)

print(f"Total Employees: {total_employees}")
print(f"Employees Left: {employees_left}")
print(f"Employees Stayed: {employees_stayed}")
print(f"Overall Attrition Rate: {attrition_rate:.2f}%")

if department_result is not None and not department_result.empty:
    print("\\nHighest Department Attrition:")
    print(department_result.iloc[0].to_string())

if role_result is not None and not role_result.empty:
    print("\\nHighest Job Role Attrition:")
    print(role_result.iloc[0].to_string())

print("\\nRecommendations:")
print("1. Investigate departments with high attrition.")
print("2. Review salary competitiveness.")
print("3. Improve employee satisfaction.")
print("4. Monitor early employee retention.")
print("5. Evaluate overtime and work-life balance.")
print("\\nNote: These are observational findings, not causal conclusions.")
""")

markdown("## 17. Export Results")

code("""
kpi.to_csv(REPORT_DIR / "overall_kpis.csv", index=False)

results_to_export = {
    "department": department_result,
    "jobrole": role_result,
    "salary": salary_result if "salary_result" in globals() else None,
    "overtime": overtime_result if "overtime_result" in globals() else None,
    "satisfaction": satisfaction_result if "satisfaction_result" in globals() else None,
    "worklife": worklife_result if "worklife_result" in globals() else None,
    "tenure": tenure_result if "tenure_result" in globals() else None
}

for name, result in results_to_export.items():
    if result is not None:
        result.to_csv(REPORT_DIR / f"{name}_analysis.csv", index=False)

print("Analysis results exported successfully!")
print("Charts saved:", CHART_DIR)
print("Reports saved:", REPORT_DIR)
""")

markdown("""## 18. Conclusion

This project combines SQL-based data analysis with Python visualization to understand employee attrition.

The analysis helps identify employee groups and workplace factors associated with higher attrition.

**Project Status:** Analysis notebook prepared.
""")

notebook = {
    "cells": cells,
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python",
            "version": "3"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 5
}

output = notebook_dir / "Employee_Attrition_Analysis.ipynb"

with open(output, "w", encoding="utf-8") as f:
    json.dump(notebook, f, indent=2, ensure_ascii=False)

print("\nNOTEBOOK CREATED SUCCESSFULLY!")
print("Location:", output)
print("Total cells:", len(cells))
print("Existing SQL results preserved.")
print("Existing charts preserved.")
