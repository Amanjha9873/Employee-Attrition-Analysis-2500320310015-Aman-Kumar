# Power BI DAX Measures Documentation

## Employee Attrition Analysis

**Project:** Employee Attrition Analysis
**Platform:** Microsoft Power BI
**Total Measures:** 8

---

## 1. Introduction

DAX (Data Analysis Expressions) is used in Power BI
to create calculations and analytical measures.

The eight measures in this project support workforce
analysis, employee retention, salary analysis and
attrition monitoring.

## 2. DAX Measures

### 1. Total Employees

Formula:
Total Employees = DISTINCTCOUNT(employees_clean[EmployeeID])

Explanation:
Counts unique employee IDs in the dataset.

Business Purpose:
Measures the total workforce and provides the base
for employee attrition calculations.

### 2. Employees Left

Formula:
Employees Left = CALCULATE([Total Employees],
employees_clean[Attrition] = "Yes")

Explanation:
CALCULATE applies a filter to count employees whose
attrition status is Yes.

Business Purpose:
Measures the number of employees who left the company.

### 3. Active Employees

Formula:
Active Employees = CALCULATE([Total Employees],
employees_clean[Attrition] = "No")

Explanation:
Counts employees whose attrition status is No.

Business Purpose:
Measures the employees retained by the organization.

### 4. Attrition Rate

Formula:
Attrition Rate = DIVIDE([Employees Left],
[Total Employees], 0)

Explanation:
Divides employees who left by total employees.
DIVIDE handles division by zero safely.

Business Purpose:
Measures the percentage of employees leaving
the organization.

Formatting: Percentage, 2 decimal places.

### 5. Average Monthly Income

Formula:
Average Monthly Income = AVERAGE(employees_clean[MonthlyIncome])

Explanation:
Calculates the average monthly salary of employees.

Business Purpose:
Helps HR analyze compensation levels across
departments and job roles.

Formatting: INR currency.

### 6. Average Employee Age

Formula:
Average Employee Age = AVERAGE(employees_clean[Age])

Explanation:
Calculates the average age of employees.

Business Purpose:
Helps understand workforce demographics.

Formatting: Decimal, 1 place.

### 7. Average Years at Company

Formula:
Average Years at Company =
AVERAGE(employees_clean[YearsAtCompany])

Explanation:
Calculates the average employee tenure.

Business Purpose:
Helps understand employee retention and loyalty.

Formatting: Decimal, 1 place.

### 8. Average Work Experience

Formula:
Average Work Experience =
AVERAGE(employees_clean[TotalWorkingYears])

Explanation:
Calculates average total professional experience.

Business Purpose:
Helps understand workforce experience and seniority.

Formatting: Decimal, 1 place.

---

## 3. DAX Functions Used

| Function | Purpose |
|---|---|
| DISTINCTCOUNT | Counts unique values |
| CALCULATE | Modifies filter context |
| DIVIDE | Performs safe division |
| AVERAGE | Calculates arithmetic mean |

## 4. Filter Context

DAX measures respond dynamically to applicable
Power BI filters and slicers.

For example, selecting a department allows the
dashboard to calculate employee metrics for that
department, provided the data model supports the filter.

## 5. Dashboard Integration

### Page 1: Executive Overview
Provides management-level workforce KPIs.

### Page 2: Employee Analysis
Focuses on workforce demographics, salary and experience.

### Page 3: Attrition Insights
Focuses on employee exits, retention and attrition patterns.

## 6. Business Benefits

1. Workforce monitoring.
2. Employee retention analysis.
3. Compensation analysis.
4. Demographic analysis.
5. Professional experience analysis.
6. Department-level comparisons.
7. Interactive HR reporting.
8. Data-driven management decisions.

## 7. Technical Notes

- Primary table: employees_clean
- EmployeeID is used for unique employee counting.
- Attrition values are Yes and No.
- DIVIDE prevents division-by-zero errors.
- Measures depend on correct data types and relationships.

## 8. Conclusion

Eight DAX measures provide the calculation foundation
for the three-page Employee Attrition Analysis dashboard.

They transform employee records into meaningful
business metrics that support HR analytics and
management decision-making.

**Documentation Status: Created**
