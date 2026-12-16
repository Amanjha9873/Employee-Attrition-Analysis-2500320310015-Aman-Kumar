# Employee Attrition Analysis – SQL Business Intelligence Report

## 1. Project Overview

This project analyses employee attrition using SQL and a structured employee dataset containing 1,500 records.

The objective is to identify patterns associated with employee turnover by analysing departments, job roles, salary categories, attendance, job satisfaction, work-life balance and professional experience.

**Tools Used:**
- SQLite
- SQL
- Python
- Pandas
- Data Visualization

## 2. Dataset Overview

The database contains three primary tables:

| Table | Description | Records |
|---|---|---:|
| Employees | Employee demographics, salary, department and attrition | 1,500 |
| Attendance | Overtime, working hours and absence information | 1,500 |
| Performance | Job satisfaction and work-life balance | 1,500 |

The tables are connected using EmployeeID.

## 3. SQL Techniques Used

The project demonstrates the following SQL concepts:

- SELECT and WHERE
- GROUP BY and ORDER BY
- COUNT(), SUM() and AVG()
- CASE WHEN statements
- ROUND() functions
- INNER JOIN
- Conditional aggregation
- Data categorization
- Attrition rate calculations

## 4. Overall Business Statistics

| Metric | Value |
|---|---:|
| Total Employees | 1,500 |
| Employees Who Left | 241 |
| Employees Who Stayed | 1,259 |
| Overall Attrition Rate | 16.07% |

**Formula:**

Attrition Rate = (Employees Who Left / Total Employees) × 100

= (241 / 1500) × 100

= 16.07%

## 5. SQL Analysis and Results

### Query 1: Department-wise Attrition

| Department | Employees | Left | Attrition Rate |
|---|---:|---:|---:|
| HR | 216 | 48 | 22.22% |
| Finance | 231 | 41 | 17.75% |
| Operations | 214 | 36 | 16.82% |
| Marketing | 217 | 35 | 16.13% |
| Sales | 202 | 30 | 14.85% |
| Research | 210 | 27 | 12.86% |
| IT | 210 | 24 | 11.43% |

**Insight:** HR has the highest attrition rate at 22.22%, while IT has the lowest at 11.43%.

### Query 2: Job Role-wise Attrition

| Job Role | Employees | Left | Attrition Rate |
|---|---:|---:|---:|
| Developer | 250 | 45 | 18.00% |
| Specialist | 252 | 44 | 17.46% |
| Consultant | 258 | 45 | 17.44% |
| Manager | 237 | 40 | 16.88% |
| Analyst | 241 | 34 | 14.11% |
| Executive | 262 | 33 | 12.60% |

**Insight:** Developers have the highest attrition rate, indicating a need to investigate role-specific retention challenges.

### Query 3: Salary Category vs Attrition

| Salary Category | Employees | Left | Attrition Rate |
|---|---:|---:|---:|
| Low Salary | 368 | 64 | 17.39% |
| High Salary | 573 | 97 | 16.93% |
| Medium Salary | 559 | 80 | 14.31% |

**Insight:** The low-salary category has the highest attrition rate at 17.39%.

### Query 4: Overtime vs Attrition

| Overtime | Employees | Left | Attrition Rate |
|---|---:|---:|---:|
| No | 1,060 | 170 | 16.04% |
| Yes | 440 | 71 | 16.14% |

**Insight:** Attrition rates are nearly identical between employees working overtime and those who do not.

Overtime alone does not show a meaningful difference in this dataset.

### Query 5: Job Satisfaction vs Attrition

| Satisfaction Level | Employees | Left | Attrition Rate |
|---|---:|---:|---:|
| 1 | 371 | 59 | 15.90% |
| 2 | 367 | 50 | 13.62% |
| 3 | 362 | 65 | 17.96% |
| 4 | 400 | 67 | 16.75% |

**Insight:** Satisfaction level 3 has the highest attrition rate at 17.96%.

This suggests that employee satisfaction should be investigated alongside other workplace factors.

### Query 6: Work-Life Balance vs Attrition

| Balance Level | Employees | Left | Attrition Rate |
|---|---:|---:|---:|
| 1 | 372 | 58 | 15.59% |
| 2 | 377 | 59 | 15.65% |
| 3 | 359 | 63 | 17.55% |
| 4 | 392 | 61 | 15.56% |

**Insight:** Work-life balance level 3 has the highest attrition rate at 17.55%.

### Query 7: Absence Category vs Attrition

| Absence Category | Employees | Left | Attrition Rate |
|---|---:|---:|---:|
| Low Absence | 231 | 38 | 16.45% |
| High Absence | 751 | 122 | 16.25% |
| Medium Absence | 518 | 81 | 15.64% |

**Insight:** Attrition rates are relatively similar across all three absence categories.

### Query 8: Average Salary Comparison

| Employee Status | Employees | Average Monthly Income |
|---|---:|---:|
| Stayed | 1,259 | 84,676.77 |
| Left | 241 | 81,709.63 |

**Insight:** Employees who left earned approximately 3.50% less on average than employees who stayed.

### Query 9: Department-wise Average Salary

| Department | Employees | Average Salary |
|---|---:|---:|
| IT | 210 | 86,731.00 |
| Sales | 202 | 86,287.63 |
| Marketing | 217 | 86,164.69 |
| Operations | 214 | 85,211.75 |
| Finance | 231 | 82,139.37 |
| Research | 210 | 82,010.02 |
| HR | 216 | 81,144.04 |

**Insight:** IT has the highest average monthly salary, while HR has the lowest.

This is worth investigating alongside HR's higher attrition rate.

### Query 10: Experience Category vs Attrition

| Experience | Employees | Left | Attrition Rate |
|---|---:|---:|---:|
| 0–1 Years | 100 | 18 | 18.00% |
| 10+ Years | 997 | 165 | 16.55% |
| 5–9 Years | 246 | 40 | 16.26% |
| 2–4 Years | 157 | 18 | 11.46% |

**Insight:** Employees with 0–1 years of experience at the company have the highest attrition rate.

Early-career retention deserves additional attention.

## 6. Major Business Findings

Based on the SQL analysis:

1. HR has the highest departmental attrition rate (22.22%).
2. Developers have the highest job-role attrition rate (18%).
3. Low-salary employees show relatively higher attrition.
4. Overtime does not show a significant difference in attrition.
5. Job satisfaction level 3 has the highest attrition.
6. Work-life balance level 3 has the highest attrition.
7. Employees who left earned approximately 3.50% less on average.
8. IT has the highest average monthly salary.
9. Employees in their first year show the highest attrition rate.

## 7. Business Recommendations

### Improve Employee Retention
Investigate the reasons behind higher attrition in HR and developer roles.

### Review Compensation
Evaluate salary structures and career growth opportunities, particularly for lower-paid employees.

### Strengthen Employee Onboarding
Introduce structured onboarding, mentorship and regular feedback for new employees.

### Improve Employee Satisfaction
Conduct employee surveys to understand satisfaction and workplace concerns.

### Monitor Work-Life Balance
Investigate workload distribution and employee well-being.

### Use Data-Driven HR Decisions
Build regular reporting systems to monitor attrition patterns and identify departments requiring attention.

## 8. Conclusion

The SQL analysis of 1,500 employee records provides useful insights into employee attrition patterns.

The overall attrition rate is 16.07%.

Department, job role, salary, satisfaction and professional experience reveal different patterns that can help HR teams investigate employee turnover.

The analysis demonstrates how SQL can transform structured employee data into meaningful business insights and support evidence-based decision-making.

## 9. Project Files

| File | Purpose |
|---|---|
| advanced_analysis.sql | Advanced SQL business analysis |
| analysis.sql | Additional SQL analysis |
| results/ | Exported SQL query results |
| SQL_Analysis_Report.md | Consolidated SQL business report |

---

**Project:** Employee Attrition Analysis  
**Focus:** SQL Business Intelligence and Data Analytics  
**Dataset Size:** 1,500 Employees
