import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==========================================
# EMPLOYEE ATTRITION ANALYSIS - VISUALIZATION
# ==========================================

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "sql" / "results"
OUTPUT_DIR = BASE_DIR / "visualization" / "charts"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Visualization style
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)
plt.rcParams["figure.dpi"] = 120


# ==========================================
# FUNCTION TO LOAD SQL RESULTS
# ==========================================

def load_data(query_number):
    file_path = DATA_DIR / f"query_{query_number}.csv"
    return pd.read_csv(file_path)


# ==========================================
# CHART 1: DEPARTMENT-WISE ATTRITION
# ==========================================

df = load_data(1)

plt.figure()
sns.barplot(data=df, x="Department", y="AttritionRate")

plt.title("Department-wise Employee Attrition")
plt.xlabel("Department")
plt.ylabel("Attrition Rate (%)")
plt.xticks(rotation=30)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "department_attrition.png")
plt.close()


# ==========================================
# CHART 2: JOB ROLE-WISE ATTRITION
# ==========================================

df = load_data(2)

plt.figure()
sns.barplot(data=df, x="JobRole", y="AttritionRate")

plt.title("Job Role-wise Employee Attrition")
plt.xlabel("Job Role")
plt.ylabel("Attrition Rate (%)")
plt.xticks(rotation=30)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "jobrole_attrition.png")
plt.close()


# ==========================================
# CHART 3: SALARY CATEGORY VS ATTRITION
# ==========================================

df = load_data(3)

plt.figure()
sns.barplot(data=df, x="SalaryCategory", y="AttritionRate")

plt.title("Salary Category vs Employee Attrition")
plt.xlabel("Salary Category")
plt.ylabel("Attrition Rate (%)")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "salary_attrition.png")
plt.close()


# ==========================================
# CHART 4: OVERTIME VS ATTRITION
# ==========================================

df = load_data(4)

plt.figure()
sns.barplot(data=df, x="OverTime", y="AttritionRate")

plt.title("Overtime vs Employee Attrition")
plt.xlabel("Overtime")
plt.ylabel("Attrition Rate (%)")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "overtime_attrition.png")
plt.close()


# ==========================================
# CHART 5: JOB SATISFACTION VS ATTRITION
# ==========================================

df = load_data(5)

plt.figure()
sns.barplot(data=df, x="JobSatisfaction", y="AttritionRate")

plt.title("Job Satisfaction vs Employee Attrition")
plt.xlabel("Job Satisfaction Level")
plt.ylabel("Attrition Rate (%)")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "satisfaction_attrition.png")
plt.close()


# ==========================================
# CHART 6: WORK-LIFE BALANCE VS ATTRITION
# ==========================================

df = load_data(6)

plt.figure()
sns.barplot(data=df, x="WorkLifeBalance", y="AttritionRate")

plt.title("Work-Life Balance vs Employee Attrition")
plt.xlabel("Work-Life Balance Level")
plt.ylabel("Attrition Rate (%)")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "worklife_attrition.png")
plt.close()


# ==========================================
# CHART 7: ABSENCE VS ATTRITION
# ==========================================

df = load_data(7)

plt.figure()
sns.barplot(data=df, x="AbsenceCategory", y="AttritionRate")

plt.title("Absence Category vs Employee Attrition")
plt.xlabel("Absence Category")
plt.ylabel("Attrition Rate (%)")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "absence_attrition.png")
plt.close()


# ==========================================
# CHART 8: AVERAGE MONTHLY INCOME
# ==========================================

df = load_data(8)

plt.figure()
sns.barplot(data=df, x="Attrition", y="AverageMonthlyIncome")

plt.title("Average Monthly Income: Stayed vs Left")
plt.xlabel("Employee Attrition")
plt.ylabel("Average Monthly Income")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "average_income.png")
plt.close()


# ==========================================
# CHART 9: DEPARTMENT-WISE AVERAGE SALARY
# ==========================================

df = load_data(9)

plt.figure()
sns.barplot(data=df, x="Department", y="AverageSalary")

plt.title("Department-wise Average Salary")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.xticks(rotation=30)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "department_salary.png")
plt.close()


# ==========================================
# CHART 10: EXPERIENCE VS ATTRITION
# ==========================================

df = load_data(10)

plt.figure()
sns.barplot(data=df, x="ExperienceCategory", y="AttritionRate")

plt.title("Experience Category vs Employee Attrition")
plt.xlabel("Experience Category")
plt.ylabel("Attrition Rate (%)")
plt.xticks(rotation=20)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "experience_attrition.png")
plt.close()


# ==========================================
# COMPLETION MESSAGE
# ==========================================

print("\nSUCCESS: All 10 charts generated!")

print(f"\nCharts saved in: {OUTPUT_DIR}")

for file in OUTPUT_DIR.glob("*.png"):
    print(file.name)