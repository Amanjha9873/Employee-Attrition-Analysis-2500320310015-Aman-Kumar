-- ==========================================
-- EMPLOYEE ATTRITION ANALYSIS
-- SQL BUSINESS ANALYSIS
-- ==========================================

-- QUERY 1: Overall Employee Statistics

SELECT
    COUNT(*) AS TotalEmployees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS EmployeesLeft,
    SUM(CASE WHEN Attrition = 'No' THEN 1 ELSE 0 END) AS ActiveEmployees,
    ROUND(
        100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS AttritionRate
FROM Employees;


-- QUERY 2: Department-wise Attrition

SELECT
    Department,
    COUNT(*) AS TotalEmployees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS EmployeesLeft,
    ROUND(
        100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS AttritionRate
FROM Employees
GROUP BY Department
ORDER BY AttritionRate DESC;


-- QUERY 3: Job Role-wise Attrition

SELECT
    JobRole,
    COUNT(*) AS TotalEmployees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS EmployeesLeft
FROM Employees
GROUP BY JobRole
ORDER BY EmployeesLeft DESC;


-- QUERY 4: Salary vs Attrition

SELECT
    CASE
        WHEN MonthlyIncome < 40000 THEN 'Low Salary'
        WHEN MonthlyIncome < 80000 THEN 'Medium Salary'
        ELSE 'High Salary'
    END AS SalaryCategory,
    COUNT(*) AS TotalEmployees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS EmployeesLeft
FROM Employees
GROUP BY SalaryCategory
ORDER BY EmployeesLeft DESC;


-- QUERY 5: Overtime vs Attrition

SELECT
    A.OverTime,
    COUNT(*) AS TotalEmployees,
    SUM(CASE WHEN E.Attrition = 'Yes' THEN 1 ELSE 0 END) AS EmployeesLeft,
    ROUND(
        100.0 * SUM(CASE WHEN E.Attrition = 'Yes' THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS AttritionRate
FROM Employees E
JOIN Attendance A
ON E.EmployeeID = A.EmployeeID
GROUP BY A.OverTime;


-- QUERY 6: Job Satisfaction vs Attrition

SELECT
    P.JobSatisfaction,
    COUNT(*) AS TotalEmployees,
    SUM(CASE WHEN E.Attrition = 'Yes' THEN 1 ELSE 0 END) AS EmployeesLeft
FROM Employees E
JOIN Performance P
ON E.EmployeeID = P.EmployeeID
GROUP BY P.JobSatisfaction
ORDER BY P.JobSatisfaction;


-- QUERY 7: Work-Life Balance vs Attrition

SELECT
    P.WorkLifeBalance,
    COUNT(*) AS TotalEmployees,
    SUM(CASE WHEN E.Attrition = 'Yes' THEN 1 ELSE 0 END) AS EmployeesLeft
FROM Employees E
JOIN Performance P
ON E.EmployeeID = P.EmployeeID
GROUP BY P.WorkLifeBalance
ORDER BY P.WorkLifeBalance;


-- QUERY 8: Years at Company vs Attrition

SELECT
    CASE
        WHEN YearsAtCompany < 2 THEN '0-1 Years'
        WHEN YearsAtCompany < 5 THEN '2-4 Years'
        WHEN YearsAtCompany < 10 THEN '5-9 Years'
        ELSE '10+ Years'
    END AS ExperienceCategory,
    COUNT(*) AS TotalEmployees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS EmployeesLeft
FROM Employees
GROUP BY ExperienceCategory
ORDER BY EmployeesLeft DESC;


-- QUERY 9: Average Salary Comparison

SELECT
    Attrition,
    COUNT(*) AS Employees,
    ROUND(AVG(MonthlyIncome), 2) AS AverageMonthlyIncome
FROM Employees
GROUP BY Attrition;


-- QUERY 10: Attendance and Attrition

SELECT
    CASE
        WHEN A.AbsentDays < 5 THEN 'Low Absence'
        WHEN A.AbsentDays < 15 THEN 'Medium Absence'
        ELSE 'High Absence'
    END AS AbsenceCategory,
    COUNT(*) AS TotalEmployees,
    SUM(CASE WHEN E.Attrition = 'Yes' THEN 1 ELSE 0 END) AS EmployeesLeft
FROM Employees E
JOIN Attendance A
ON E.EmployeeID = A.EmployeeID
GROUP BY AbsenceCategory;


-- END OF SQL ANALYSIS
