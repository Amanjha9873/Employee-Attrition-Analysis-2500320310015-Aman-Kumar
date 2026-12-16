# EMPLOYEE ATTRITION ANALYSIS
## Comprehensive Data Analytics Project Report

**Project:** Employee Attrition Analysis  
**Date:** 16 December 2026  
**Dataset Size:** 1,500 Employees

---

# 1. EXECUTIVE SUMMARY

Employee Attrition Analysis is a data analytics project designed to identify employee turnover patterns and examine factors associated with employees leaving an organization.

The project uses Python, Pandas, SQL, Matplotlib, Seaborn, Jupyter Notebook and Streamlit.

The analysis covers 1,500 employee records.

Key results:

- Total Employees: 1,500
- Employees Left: 241
- Active Employees: 1,259
- Overall Attrition Rate: 16.07%
- Highest Attrition Department: HR (22.22%)
- Highest Attrition Job Role: Developer (18.00%)

The analysis provides insights into department-wise attrition, salary, experience, overtime, job satisfaction, work-life balance and employee attendance.

# 2. PROJECT OBJECTIVES

1. Analyze employee attrition patterns.
2. Identify departments with higher employee turnover.
3. Examine attrition across different job roles.
4. Analyze salary and income patterns.
5. Study the relationship between overtime and attrition.
6. Examine job satisfaction and work-life balance.
7. Analyze employee absence and experience.
8. Perform business analysis using SQL.
9. Create meaningful data visualizations.
10. Develop an interactive Streamlit dashboard.

# 3. TECHNOLOGIES USED

| Technology | Purpose |
|---|---|
| Python | Data analysis and processing |
| Pandas | Data manipulation |
| NumPy | Numerical calculations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| SQL | Business queries |
| Jupyter Notebook | Exploratory analysis |
| Streamlit | Interactive dashboard |
| CSV | Dataset storage |
| PowerShell | Project execution and automation |

# 4. DATASET DESCRIPTION

The project uses three cleaned datasets.

## 4.1 Employee Dataset

File: employees_clean.csv

Columns:
- EmployeeID
- Age
- Gender
- Department
- JobRole
- MonthlyIncome
- YearsAtCompany
- TotalWorkingYears
- Attrition

## 4.2 Attendance Dataset

File: attendance_clean.csv

Columns:
- EmployeeID
- OverTime
- WorkHoursPerWeek
- AbsentDays

## 4.3 Performance Dataset

File: performance_clean.csv

The project also uses job satisfaction and work-life-balance information.

The displayed dataset checks report 1,500 records.

# 5. METHODOLOGY

The project follows these steps:

1. Data collection and loading.
2. Data cleaning and preprocessing.
3. Exploratory Data Analysis.
4. Statistical calculations.
5. SQL business analysis.
6. Data visualization.
7. Dashboard development.
8. Business insights and recommendations.

## Attrition Rate Formula

Attrition Rate = (Employees Left / Total Employees) * 100

Overall Attrition Rate:

(241 / 1500) * 100 = 16.07%

# 6. OVERALL EMPLOYEE ANALYSIS

| Metric | Value |
|---|---:|
| Total Employees | 1500 |
| Employees Left | 241 |
| Active Employees | 1259 |
| Attrition Rate | 16.07% |

Approximately 16.07% of employees in the dataset are marked as having left the organization.

# 7. DEPARTMENT-WISE ATTRITION ANALYSIS

| Department | Total Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| HR | 216 | 48 | 22.22% |
| Finance | 231 | 41 | 17.75% |
| Operations | 214 | 36 | 16.82% |
| Marketing | 217 | 35 | 16.13% |
| Sales | 202 | 30 | 14.85% |
| Research | 210 | 27 | 12.86% |
| IT | 210 | 24 | 11.43% |

### Findings

- HR has the highest attrition rate at 22.22%.
- Finance is second at 17.75%.
- IT has the lowest attrition rate at 11.43%.
- HR and Finance require further investigation.

# 8. JOB ROLE ANALYSIS

| Job Role | Total Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| Developer | 250 | 45 | 18.00% |
| Specialist | 252 | 44 | 17.46% |
| Consultant | 258 | 45 | 17.44% |
| Manager | 237 | 40 | 16.88% |
| Analyst | 241 | 34 | 14.11% |
| Executive | 262 | 33 | 12.60% |

### Findings

- Developers have the highest attrition rate.
- Specialists and Consultants also show relatively high attrition.
- Executives have the lowest attrition rate.

# 9. SALARY CATEGORY ANALYSIS

| Salary Category | Total Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| Low Salary | 368 | 64 | 17.39% |
| High Salary | 573 | 97 | 16.93% |
| Medium Salary | 559 | 80 | 14.31% |

### Findings

- Low Salary has the highest reported attrition rate.
- High Salary follows closely.
- Medium Salary has the lowest rate.

Note: Another SQL script generated different salary-category totals. The salary-band definitions must be standardized before final business interpretation.

# 10. OVERTIME ANALYSIS

| Overtime | Total Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| No | 1060 | 170 | 16.04% |
| Yes | 440 | 71 | 16.14% |

### Findings

Employees working overtime have an attrition rate of 16.14%, compared with 16.04% for employees not working overtime.

The difference is very small in this dataset.

# 11. JOB SATISFACTION ANALYSIS

| Satisfaction Score | Total Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| 1 | 371 | 59 | 15.90% |
| 2 | 367 | 50 | 13.62% |
| 3 | 362 | 65 | 17.96% |
| 4 | 400 | 67 | 16.75% |

### Findings

- Score 3 has the highest attrition rate.
- Score 2 has the lowest attrition rate.
- The pattern is not strictly linear.

# 12. WORK-LIFE BALANCE ANALYSIS

| Score | Total Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| 1 | 372 | 58 | 15.59% |
| 2 | 377 | 59 | 15.65% |
| 3 | 359 | 63 | 17.55% |
| 4 | 392 | 61 | 15.56% |

### Findings

Score 3 has the highest reported attrition rate at 17.55%.

The remaining categories have relatively similar rates.

# 13. EMPLOYEE ABSENCE ANALYSIS

| Absence Category | Total Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| Low Absence | 231 | 38 | 16.45% |
| High Absence | 751 | 122 | 16.25% |
| Medium Absence | 518 | 81 | 15.64% |

### Findings

The attrition rates across absence categories are relatively close.

Low Absence has the highest reported rate at 16.45%.

# 14. INCOME COMPARISON

| Attrition Status | Employees | Average Monthly Income |
|---|---:|---:|
| No | 1259 | 84676.77 |
| Yes | 241 | 81709.63 |

### Findings

Employees who left had a lower average monthly income than active employees.

The difference is approximately 2,967.14 in the dataset's income units.

This comparison does not establish that income differences caused attrition.

# 15. DEPARTMENT-WISE AVERAGE SALARY

| Department | Employees | Average Salary |
|---|---:|---:|
| IT | 210 | 86731.00 |
| Sales | 202 | 86287.63 |
| Marketing | 217 | 86164.69 |
| Operations | 214 | 85211.75 |
| Finance | 231 | 82139.37 |
| Research | 210 | 82010.02 |
| HR | 216 | 81144.04 |

### Findings

- IT has the highest average salary.
- HR has the lowest average salary.
- HR also has the highest department attrition rate.

This observation requires further investigation before drawing conclusions.

# 16. EXPERIENCE-WISE ATTRITION ANALYSIS

| Experience | Total Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| 0-1 Years | 100 | 18 | 18.00% |
| 10+ Years | 997 | 165 | 16.55% |
| 5-9 Years | 246 | 40 | 16.26% |
| 2-4 Years | 157 | 18 | 11.46% |

### Findings

- Employees with 0-1 years of experience have the highest attrition rate.
- Employees with 2-4 years have the lowest attrition rate.
- The 10+ years group has the largest number of employees.

# 17. KEY BUSINESS INSIGHTS

The major findings of the project are:

1. Overall employee attrition is 16.07%.
2. HR has the highest department attrition rate.
3. Developers have the highest job-role attrition rate.
4. Low Salary has the highest rate in the advanced SQL salary analysis.
5. Overtime groups show almost identical attrition rates.
6. Job satisfaction scores show a non-linear pattern.
7. Work-life-balance categories have relatively similar attrition rates.
8. Employees who left have lower average monthly income.
9. The 0-1 year experience group has the highest experience-category attrition rate.

# 18. BUSINESS RECOMMENDATIONS

Based on the analysis, the following actions can be investigated:

### 18.1 Department Retention

Investigate HR and Finance to understand their higher attrition rates.

### 18.2 Employee Onboarding

Improve onboarding, mentoring and training for employees in their first year.

### 18.3 Career Development

Review promotion opportunities and career progression for Developers and Specialists.

### 18.4 Compensation Review

Compare salaries across similar roles and experience levels.

### 18.5 Employee Feedback

Conduct regular employee satisfaction surveys.

### 18.6 Work-Life Balance

Investigate working hours, overtime patterns and employee workload.

# 19. STREAMLIT DASHBOARD

An interactive Streamlit dashboard was developed for the project.

The dashboard presents employee attrition information through:

- Overall business KPIs.
- Department-wise analysis.
- Job-role analysis.
- Salary analysis.
- Employee attendance information.
- Business overview.
- Interactive visualizations.

The dashboard is intended to make the analytical results easier to understand.

# 20. PROJECT STRUCTURE

Employee-Attrition-Analysis/

- app/
  - streamlit_app.py
- data/
  - Cleaned datasets
- python/
  - Python analysis scripts
- sql/
  - SQL queries
  - results/
- visualization/
  - charts/
- notebooks/
  - Jupyter Notebook
- reports/
  - SQL_Analysis_Report.md
  - SQL_Query_Documentation.md
  - sql_analysis_report.txt
  - sql_results/
  - notebook_results/

# 21. DATA QUALITY AND VALIDATION

Before final submission, verify:

1. Employee IDs and dataset joins.
2. Missing and duplicate records.
3. Attrition status definitions.
4. Salary-category thresholds.
5. Absence-category thresholds.
6. Experience-category definitions.
7. Consistency between SQL scripts.
8. Dashboard data file paths.

The salary-category results from the two SQL scripts currently differ and should be reconciled.

# 22. PROJECT LIMITATIONS

- The analysis is descriptive, not causal.
- The source and representativeness of the dataset are not established in the available execution logs.
- Salary-category definitions need reconciliation.
- Statistical significance testing has not been documented.
- Predictive modelling has not been included in the reported results.
- Some category thresholds require further documentation.

# 23. CONCLUSION

The Employee Attrition Analysis project demonstrates how data analytics can help organizations understand employee turnover patterns.

Using Python, SQL, data visualization and Streamlit, the project examines 1,500 employee records and identifies important patterns across departments, job roles, salary categories, experience, overtime, satisfaction and attendance.

The overall attrition rate is 16.07%.

HR and Developer roles show comparatively high attrition rates, while the 0-1 year experience group also deserves attention.

The analysis provides a foundation for further HR investigation and data-driven retention planning.

The project also demonstrates practical skills in data cleaning, exploratory analysis, SQL querying, visualization, reporting and dashboard development.

# 24. SQL QUERIES EXECUTED

A total of 10 advanced SQL queries were successfully executed.

The queries cover:

1. Department-wise attrition.
2. Job-role-wise attrition.
3. Salary-category-wise attrition.
4. Overtime-wise attrition.
5. Job-satisfaction-wise attrition.
6. Work-life-balance-wise attrition.
7. Absence-category-wise attrition.
8. Average income by attrition status.
9. Average salary by department.
10. Experience-category-wise attrition.

All ten advanced SQL query executions reported success.

---

END OF REPORT
