# SQL Query Documentation

## Employee Attrition Analysis

This document contains the actual SQL queries used in the project.

**Database:** SQLite

**Source:** `sql/advanced_analysis.sql`

**Validation:** 10 queries passed; 0 failed.

## SQL Concepts Demonstrated

- SELECT and FROM
- GROUP BY and ORDER BY
- INNER JOIN
- CASE WHEN
- COUNT(), SUM() and AVG()
- ROUND()
- Conditional aggregation
- Data categorization

## Complete SQL Queries

### Query 1: Department-wise attrition rate

**Business Purpose:** Identifies departments with the highest employee attrition rate.

```sql
SELECT Department,
       COUNT(*) AS TotalEmployees,
       SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS EmployeesLeft,
       ROUND(100.0 * SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS AttritionRate
FROM Employees
GROUP BY Department
ORDER BY AttritionRate DESC
```

### Query 2: Job role-wise attrition

**Business Purpose:** Compares employee turnover across different job roles.

```sql
SELECT JobRole,
       COUNT(*) AS TotalEmployees,
       SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS EmployeesLeft,
       ROUND(100.0 * SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS AttritionRate
FROM Employees
GROUP BY JobRole
ORDER BY AttritionRate DESC
```

### Query 3: Salary category vs attrition

**Business Purpose:** Examines attrition across low, medium and high salary categories.

```sql
SELECT
       CASE
           WHEN MonthlyIncome < 50000 THEN 'Low Salary'
           WHEN MonthlyIncome < 100000 THEN 'Medium Salary'
           ELSE 'High Salary'
       END AS SalaryCategory,
       COUNT(*) AS TotalEmployees,
       SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS EmployeesLeft,
       ROUND(100.0 * SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS AttritionRate
FROM Employees
GROUP BY SalaryCategory
ORDER BY AttritionRate DESC
```

### Query 4: Overtime vs attrition

**Business Purpose:** Compares attrition between employees working overtime and those who do not.

```sql
SELECT a.OverTime,
       COUNT(*) AS TotalEmployees,
       SUM(CASE WHEN e.Attrition='Yes' THEN 1 ELSE 0 END) AS EmployeesLeft,
       ROUND(100.0 * SUM(CASE WHEN e.Attrition='Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS AttritionRate
FROM Employees e
JOIN Attendance a ON e.EmployeeID = a.EmployeeID
GROUP BY a.OverTime
```

### Query 5: Job satisfaction vs attrition

**Business Purpose:** Investigates the relationship between job satisfaction and employee attrition.

```sql
SELECT p.JobSatisfaction,
       COUNT(*) AS TotalEmployees,
       SUM(CASE WHEN e.Attrition='Yes' THEN 1 ELSE 0 END) AS EmployeesLeft,
       ROUND(100.0 * SUM(CASE WHEN e.Attrition='Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS AttritionRate
FROM Employees e
JOIN Performance p ON e.EmployeeID = p.EmployeeID
GROUP BY p.JobSatisfaction
ORDER BY p.JobSatisfaction
```

### Query 6: Work-life balance vs attrition

**Business Purpose:** Analyses attrition across different work-life balance levels.

```sql
SELECT p.WorkLifeBalance,
       COUNT(*) AS TotalEmployees,
       SUM(CASE WHEN e.Attrition='Yes' THEN 1 ELSE 0 END) AS EmployeesLeft,
       ROUND(100.0 * SUM(CASE WHEN e.Attrition='Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS AttritionRate
FROM Employees e
JOIN Performance p ON e.EmployeeID = p.EmployeeID
GROUP BY p.WorkLifeBalance
ORDER BY p.WorkLifeBalance
```

### Query 7: Absence category vs attrition

**Business Purpose:** Examines employee absence categories and their relationship with attrition.

```sql
SELECT
       CASE
           WHEN a.AbsentDays <= 4 THEN 'Low Absence'
           WHEN a.AbsentDays <= 14 THEN 'Medium Absence'
           ELSE 'High Absence'
       END AS AbsenceCategory,
       COUNT(*) AS TotalEmployees,
       SUM(CASE WHEN e.Attrition='Yes' THEN 1 ELSE 0 END) AS EmployeesLeft,
       ROUND(100.0 * SUM(CASE WHEN e.Attrition='Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS AttritionRate
FROM Employees e
JOIN Attendance a ON e.EmployeeID = a.EmployeeID
GROUP BY AbsenceCategory
ORDER BY AttritionRate DESC
```

### Query 8: Average salary comparison

**Business Purpose:** Compares average monthly income of employees who stayed and left.

```sql
SELECT Attrition,
       COUNT(*) AS TotalEmployees,
       ROUND(AVG(MonthlyIncome), 2) AS AverageMonthlyIncome
FROM Employees
GROUP BY Attrition
```

### Query 9: Department-wise average salary

**Business Purpose:** Calculates average monthly salary across departments.

```sql
SELECT Department,
       COUNT(*) AS TotalEmployees,
       ROUND(AVG(MonthlyIncome), 2) AS AverageSalary
FROM Employees
GROUP BY Department
ORDER BY AverageSalary DESC
```

### Query 10: Experience category vs attrition

**Business Purpose:** Examines attrition across different experience categories.

```sql
SELECT
       CASE
           WHEN YearsAtCompany <= 1 THEN '0-1 Years'
           WHEN YearsAtCompany <= 4 THEN '2-4 Years'
           WHEN YearsAtCompany <= 9 THEN '5-9 Years'
           ELSE '10+ Years'
       END AS ExperienceCategory,
       COUNT(*) AS TotalEmployees,
       SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS EmployeesLeft,
       ROUND(100.0 * SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS AttritionRate
FROM Employees
GROUP BY ExperienceCategory
ORDER BY AttritionRate DESC
```

## Attrition Rate Formula

Attrition Rate = (Employees Left / Total Employees) ? 100

SQL implementation:

```sql
ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2)
```

## Validation Summary

| Metric | Result |
|---|---:|
| Total SQL Queries | 10 |
| Passed | 10 |
| Failed | 0 |
| Employees | 1,500 |
| Attendance Records | 1,500 |
| Performance Records | 1,500 |

All ten queries were executed against the SQLite database and matched their exported CSV results.

## Conclusion

These queries demonstrate practical SQL skills for employee analytics, data aggregation, relational joins and business intelligence.