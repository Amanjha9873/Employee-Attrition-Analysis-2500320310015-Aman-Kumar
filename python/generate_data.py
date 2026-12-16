
# ================================================
# PROJECT: EMPLOYEE ATTRITION ANALYSIS
# FILE: generate_data.py
# PURPOSE: Generate synthetic HR datasets
# ================================================

import os
import numpy as np
import pandas as pd

# Fixed seed for reproducibility
np.random.seed(42)

# Create output directory
os.makedirs("data/raw", exist_ok=True)

# Number of employees
N = 1500

# ================================================
# 1. EMPLOYEE DATA
# ================================================

departments = [
    "HR", "IT", "Finance", "Sales",
    "Marketing", "Operations", "Research"
]

job_roles = [
    "Manager", "Analyst", "Developer",
    "Executive", "Consultant", "Specialist"
]

employees = pd.DataFrame({
    "EmployeeID": range(1001, 1001 + N),
    "Age": np.random.randint(21, 61, N),
    "Gender": np.random.choice(
        ["Male", "Female", "Other"], N,
        p=[0.55, 0.43, 0.02]
    ),
    "Department": np.random.choice(departments, N),
    "JobRole": np.random.choice(job_roles, N),
    "MonthlyIncome": np.random.randint(20000, 150001, N),
    "YearsAtCompany": np.random.randint(0, 31, N),
    "TotalWorkingYears": np.random.randint(0, 41, N),
    "Attrition": np.random.choice(
        ["Yes", "No"], N,
        p=[0.16, 0.84]
    )
})

# ================================================
# 2. PERFORMANCE DATA
# ================================================

performance = pd.DataFrame({
    "EmployeeID": employees["EmployeeID"],
    "JobSatisfaction": np.random.randint(1, 5, N),
    "WorkLifeBalance": np.random.randint(1, 5, N),
    "PerformanceRating": np.random.randint(1, 5, N),
    "EnvironmentSatisfaction": np.random.randint(1, 5, N)
})

# ================================================
# 3. ATTENDANCE DATA
# ================================================

attendance = pd.DataFrame({
    "EmployeeID": employees["EmployeeID"],
    "OverTime": np.random.choice(
        ["Yes", "No"], N, p=[0.30, 0.70]
    ),
    "WorkHoursPerWeek": np.random.randint(30, 61, N),
    "AbsentDays": np.random.randint(0, 31, N)
})

# ================================================
# 4. INJECT DATA QUALITY ISSUES
# ================================================

# Duplicate employee records
employees = pd.concat(
    [employees, employees.sample(20, random_state=42)],
    ignore_index=True
)

# Missing values
employees.loc[
    employees.sample(25, random_state=10).index,
    "MonthlyIncome"
] = np.nan

performance.loc[
    performance.sample(20, random_state=11).index,
    "JobSatisfaction"
] = np.nan

# Invalid values
employees.loc[0, "Age"] = 150
employees.loc[1, "MonthlyIncome"] = -5000

performance.loc[2, "JobSatisfaction"] = 8

# Inconsistent text
employees.loc[3, "Department"] = " it "
employees.loc[4, "Department"] = "FINANCE"

attendance.loc[5, "OverTime"] = "YES"

# ================================================
# 5. SAVE CSV FILES
# ================================================

employees.to_csv(
    "data/raw/employees.csv", index=False
)

performance.to_csv(
    "data/raw/performance.csv", index=False
)

attendance.to_csv(
    "data/raw/attendance.csv", index=False
)

# ================================================
# 6. DISPLAY DATASET SUMMARY
# ================================================

print("Synthetic HR datasets generated successfully!")

print("\nEmployees:", len(employees))
print("Performance:", len(performance))
print("Attendance:", len(attendance))

print("\nFiles saved in data/raw/")
