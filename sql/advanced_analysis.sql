-- Query 1: Department-wise attrition rate
SELECT Department,
       COUNT(*) AS TotalEmployees,
       SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS EmployeesLeft,
       ROUND(100.0 * SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS AttritionRate
FROM Employees
GROUP BY Department
ORDER BY AttritionRate DESC;

-- Query 2: Job role-wise attrition
SELECT JobRole,
       COUNT(*) AS TotalEmployees,
       SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) AS EmployeesLeft,
       ROUND(100.0 * SUM(CASE WHEN Attrition='Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS AttritionRate
FROM Employees
GROUP BY JobRole
ORDER BY AttritionRate DESC;

-- Query 3: Salary category vs attrition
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
ORDER BY AttritionRate DESC;

-- Query 4: Overtime vs attrition
SELECT a.OverTime,
       COUNT(*) AS TotalEmployees,
       SUM(CASE WHEN e.Attrition='Yes' THEN 1 ELSE 0 END) AS EmployeesLeft,
       ROUND(100.0 * SUM(CASE WHEN e.Attrition='Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS AttritionRate
FROM Employees e
JOIN Attendance a ON e.EmployeeID = a.EmployeeID
GROUP BY a.OverTime;

-- Query 5: Job satisfaction vs attrition
SELECT p.JobSatisfaction,
       COUNT(*) AS TotalEmployees,
       SUM(CASE WHEN e.Attrition='Yes' THEN 1 ELSE 0 END) AS EmployeesLeft,
       ROUND(100.0 * SUM(CASE WHEN e.Attrition='Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS AttritionRate
FROM Employees e
JOIN Performance p ON e.EmployeeID = p.EmployeeID
GROUP BY p.JobSatisfaction
ORDER BY p.JobSatisfaction;

-- Query 6: Work-life balance vs attrition
SELECT p.WorkLifeBalance,
       COUNT(*) AS TotalEmployees,
       SUM(CASE WHEN e.Attrition='Yes' THEN 1 ELSE 0 END) AS EmployeesLeft,
       ROUND(100.0 * SUM(CASE WHEN e.Attrition='Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS AttritionRate
FROM Employees e
JOIN Performance p ON e.EmployeeID = p.EmployeeID
GROUP BY p.WorkLifeBalance
ORDER BY p.WorkLifeBalance;

-- Query 7: Absence category vs attrition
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
ORDER BY AttritionRate DESC;

-- Query 8: Average salary comparison
SELECT Attrition,
       COUNT(*) AS TotalEmployees,
       ROUND(AVG(MonthlyIncome), 2) AS AverageMonthlyIncome
FROM Employees
GROUP BY Attrition;

-- Query 9: Department-wise average salary
SELECT Department,
       COUNT(*) AS TotalEmployees,
       ROUND(AVG(MonthlyIncome), 2) AS AverageSalary
FROM Employees
GROUP BY Department
ORDER BY AverageSalary DESC;

-- Query 10: Experience category vs attrition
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
ORDER BY AttritionRate DESC;
