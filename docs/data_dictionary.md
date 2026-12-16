# Employee Attrition Analysis
## Data Dictionary

**Project:** Employee Attrition Analysis  
**Dataset Type:** Synthetic HR Dataset  
**Total Employees:** 1,500 (base dataset)  
**Data Format:** CSV  
**Purpose:** To analyze employee attrition and identify factors influencing employee turnover.

---

## 1. Employees Dataset

**File:** `data/raw/employees.csv`

Contains employee demographic, professional and salary information.

| Column | Data Type | Description |
|---|---|---|
| EmployeeID | Integer | Unique employee identification number |
| Age | Integer | Age of the employee |
| Gender | String | Gender of the employee |
| Department | String | Department in which employee works |
| JobRole | String | Designation or job role |
| MonthlyIncome | Integer | Employee's monthly salary |
| YearsAtCompany | Integer | Number of years spent at the company |
| TotalWorkingYears | Integer | Total professional experience |
| Attrition | String | Indicates whether employee left the company (Yes/No) |

**Generated Records:** 1,520 rows, including 20 intentionally duplicated records.

---

## 2. Performance Dataset

**File:** `data/raw/performance.csv`

Contains employee satisfaction and performance-related information.

| Column | Data Type | Description |
|---|---|---|
| EmployeeID | Integer | Employee identification number |
| JobSatisfaction | Integer | Employee satisfaction with their job |
| WorkLifeBalance | Integer | Employee's work-life balance rating |
| PerformanceRating | Integer | Employee performance rating |
| EnvironmentSatisfaction | Integer | Satisfaction with workplace environment |

**Generated Records:** 1,500 rows.

---

## 3. Attendance Dataset

**File:** `data/raw/attendance.csv`

Contains employee attendance and working-hours information.

| Column | Data Type | Description |
|---|---|---|
| EmployeeID | Integer | Employee identification number |
| OverTime | String | Indicates whether employee works overtime |
| WorkHoursPerWeek | Integer | Average working hours per week |
| AbsentDays | Integer | Number of absent days |

**Generated Records:** 1,500 rows.

---

## 4. Data Quality Issues

The synthetic datasets intentionally contain certain data quality issues to demonstrate real-world data cleaning techniques.

| Dataset | Data Quality Issue |
|---|---|
| Employees | 20 duplicate records |
| Employees | 25 missing MonthlyIncome values |
| Employees | Invalid Age value (150) |
| Employees | Negative MonthlyIncome (-5000) |
| Employees | Inconsistent Department values (IT, FINANCE) |
| Performance | 20 missing JobSatisfaction values |
| Performance | Invalid PerformanceRating value (8) |
| Attendance | Inconsistent OverTime values (YES instead of Yes) |

These issues will be handled during the data cleaning phase.

---

## 5. Dataset Relationships

All three datasets contain the `EmployeeID` column.

This column will be used to connect the datasets.

**Primary Dataset:** Employees

**Related Datasets:**
- Performance
- Attendance

EmployeeID will be used as the common identifier for SQL joins and integrated HR analysis.

---

## 6. Project Objective

The purpose of these datasets is to:

1. Calculate employee attrition rate.
2. Identify departments with high employee turnover.
3. Analyze the relationship between salary and attrition.
4. Study the impact of overtime on employee attrition.
5. Examine employee satisfaction and performance.
6. Analyze attendance patterns.
7. Generate meaningful business insights and recommendations.

---

**Documentation Status:** Completed  
**Project Phase:** P5 – Data Dictionary