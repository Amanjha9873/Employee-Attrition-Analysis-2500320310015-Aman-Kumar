POWER BI
EMPLOYEE ATTRITION
ANALYSIS

Interactive Workforce Analytics Dashboard

Dashboard screenshots and final page images are intentionally left for insertion by the project owner.

# 1. Executive Summary

This report documents the Power BI component of the Employee Attrition Analysis project. The dashboard presents workforce size, employee status, attrition patterns, and selected employee characteristics through three report pages. It is supported by a wider analytics workflow that includes Python-based data preparation and exploration, SQL business queries, a Jupyter Notebook, and a Streamlit dashboard.

# 2. Project Background and Objectives

Employee attrition can affect workforce continuity, recruitment effort, operational knowledge, and organizational costs. This project uses structured employee, attendance, and performance-related data to summarize attrition and make patterns easier to explore.

The Power BI dashboard was developed to:

Present key workforce and attrition indicators in a concise executive view.

Compare attrition across departments, genders, and job roles.

Explore employee demographics, income, and work-experience distributions.

Provide interactive filtering so report users can examine selected employee groups.

Bring the project’s analysis into a navigable, presentation-ready dashboard.

# 3. Dataset Overview

The dashboard uses three cleaned CSV datasets. The project execution checks showed 1,500 rows in each displayed cleaned dataset.

EmployeeID is the common identifier used to relate employee information to the other datasets. The Power BI model should retain the intended one-to-one matching only where EmployeeID uniqueness has been validated in each table.

# 4. Data Preparation and Analytical Workflow

Load the project’s source datasets and prepare cleaned CSV outputs.

Use Python and Pandas for data handling, calculations, and exploratory analysis.

Use Matplotlib/Seaborn and Jupyter Notebook for analytical charts and reproducible exploration.

Run ten SQL business-analysis queries and save their outputs for review.

Load the cleaned data into Power BI, create the data model, and define DAX measures.

Build three interactive report pages and validate their metrics and filters.

# 5. Power BI Data Model

The model is organized around employee-level data. EmployeeID acts as the linking field across the employee, attendance, and performance datasets. The employee table provides the core descriptive attributes used in the report, while attendance and performance-related fields extend the analysis.

# 6. DAX Measures

Eight core measures were created for the dashboard. These measures support the KPI cards and summary calculations used across the report pages.

The measure values respond to the report filter context. For consistency, the attrition-rate measure should use the same numerator, denominator, and attrition-status definition as the validated SQL output.

# 7. Dashboard Page Design

The Power BI report contains three pages. The page descriptions below document the intended analytical focus. Insert the corresponding screenshots from Power BI in the marked spaces.

## 7.1 Page 1 – Executive Overview

Purpose: provide a high-level view of the workforce and the overall attrition position.

The confirmed Page 1 components are:

KPI cards: Total Employees, Active Employees, Employees Left, and Attrition Rate.

Department-wise Attrition.

Gender Distribution.

Job Role-wise Attrition.

Attrition Status Distribution.

## 7.2 Page 2 – Employee Analysis

Purpose: explore the composition of the workforce through age, compensation, and work-experience dimensions. This page is designed to complement Page 1 rather than repeat its executive attrition visuals.

The Page 2 slicers confirmed during dashboard development are:

Department

Gender

Job Role

The Page 2 analysis areas documented during development are:

Employee Age Distribution.

Average Monthly Salary by Job Role.

Total Working Experience distribution.

Years at Company distribution.

## 7.3 Page 3 – Attrition Insights

Purpose: provide a deeper view of factors and employee groups associated with attrition. The broader project analysis examines salary, overtime, job satisfaction, work-life balance, absence, and experience. Use this section to describe the exact visuals and slicers present in the final Page 3 design.

Final Page 3 visuals and slicers (complete based on the finished Power BI page):

[Add visual 1 name and the business question it answers.]

[Add visual 2 name and the business question it answers.]

[Add visual 3 name and the business question it answers.]

[Add any additional visuals, slicers, or drill-through interactions.]

# 8. Key Findings from the Supporting Analysis

The following figures are from the project’s SQL analysis outputs and provide context for the Power BI dashboard. They should be reconciled with the final Power BI measures before publication.

# 9. Interactivity and Report Usage

The report pages use slicers and interactive visuals to allow users to narrow the analysis to selected employee groups. When reviewing the dashboard, users should:

Select a department, gender, or job role and observe how the page visuals respond.

Clear slicers to return to the overall workforce view.

Use visual selections and cross-filtering only where the interactions are configured intentionally.

Compare counts and rates together; a larger count may simply reflect a larger employee group.

Check that KPI cards and charts update consistently under the same filter context.

# 10. Recommendations for Further Investigation

Review HR and Finance attrition patterns using exit feedback, role expectations, workload, and manager-level context.

Examine early-tenure retention, especially onboarding, training, mentoring, and probation support.

Investigate role-specific patterns for Developers and other groups with higher observed rates.

Compare compensation within equivalent job roles, levels, and experience bands rather than relying only on broad averages.

Study overtime together with weekly work hours, department, job role, absence, and work-life-balance scores.

Where possible, enrich future analysis with exit reasons, employee engagement, promotion history, manager changes, and time-based snapshots.

# 11. Limitations and Validation Notes

The project dataset is synthetic; it should not be presented as verified company HR data.

The analysis is descriptive and does not establish causation or predict future attrition.

The full data dictionary and complete performance-table field list were not available in the project notes.

Some category thresholds, including salary and absence bands, should be documented alongside the final report.

A discrepancy between salary-band outputs was identified in supporting SQL work; standardize the bands before using those categories as final evidence.

Confirm the experience field and category logic used in each analysis (YearsAtCompany versus TotalWorkingYears).

Confirm the income unit/currency before adding a currency symbol to the dashboard.

Reconcile the final Power BI totals and rates against the validated SQL/Python outputs.

# 12. Conclusion

The Power BI dashboard completes the visualization layer of the Employee Attrition Analysis project. Across its three pages, it provides an executive summary, workforce profile analysis, and a dedicated space for deeper attrition insights. Together with Python, SQL, Jupyter Notebook, and Streamlit, the project demonstrates an end-to-end data analytics workflow—from data preparation and analysis to interactive reporting. The headline result is an overall attrition rate of 16.07% (241 of 1,500 records). The dashboard is most useful as a decision-support and exploratory tool, with further investigation required before drawing causal conclusions.

# Appendix A – Supporting Project Components

Project repository: https://github.com/Amanjha9873/Employee-Attrition-Analysis-2500320310015-Aman-Kumar

# Appendix B – Final Submission Checklist

Insert the final Power BI Page 1 screenshot.

Insert the final Power BI Page 2 screenshot.

Insert the final Power BI Page 3 screenshot.

Update Page 3 visual descriptions to match the actual report.

Check that all KPI values match the final Power BI file.

Confirm slicers, cross-filtering, labels, titles, and number formats.

Remove all square-bracketed placeholders before submission.


| Prepared by | Aman Kumar |
| --- | --- |
| Project | Employee Attrition Analysis |
| Reporting tool | Microsoft Power BI |
| Report date | 17 December 2026 |


| Headline measure | Result |
| --- | --- |
| Total employee records | 1,500 |
| Employees recorded as having left | 241 |
| Employees recorded as active | 1,259 |
| Overall attrition rate | 16.07% |


| Interpretation:  The reported overall attrition rate is 16.07%, equivalent to approximately 16 attrition records for every 100 employee records. These are descriptive results from the project dataset; they do not establish the causes of attrition. |
| --- |


| Dataset | Fields used / reported | Purpose |
| --- | --- | --- |
| employees_clean.csv | EmployeeID, Age, Gender, Department, JobRole, MonthlyIncome, YearsAtCompany, TotalWorkingYears, Attrition | Employee profile, role, income, tenure, and attrition status. |
| attendance_clean.csv | EmployeeID, OverTime, WorkHoursPerWeek, AbsentDays | Attendance and working-pattern analysis. |
| performance_clean.csv | Includes job-satisfaction and work-life-balance measures; complete field list not recorded in the available project notes. | Performance-related and employee-experience comparisons. |


| Model validation:  Before final submission, confirm that EmployeeID is unique in each table where a one-to-one relationship is intended, that relationships are active, and that joins do not duplicate employee records. |
| --- |


| Measure | Purpose |
| --- | --- |
| Total Employees | Counts the employee population represented in the current filter context. |
| Employees Left | Counts employees whose attrition status indicates that they left. |
| Active Employees | Counts employees who remain active. |
| Attrition Rate | Calculates the proportion of employees who left. |
| Average Monthly Income | Calculates average monthly income for the selected population. |
| Average Employee Age | Calculates the average age of employees in the current context. |
| Average Years at Company | Summarizes average tenure with the company. |
| Average Work Experience | Summarizes average total work experience. |


| Area | Finding |
| --- | --- |
| Overall | 241 of 1,500 employees left; overall attrition rate is 16.07%. |
| Department | HR recorded the highest reported department attrition rate at 22.22% (48 of 216). |
| Department | IT recorded the lowest reported department attrition rate at 11.43%. |
| Job role | Developer recorded the highest reported job-role attrition rate at 18.00% (45 of 250). |
| Experience | The 0–1 year experience category recorded an 18.00% attrition rate; the 2–4 year category recorded 11.46%. |
| Income | Average monthly income was 81,709.63 for employees marked as having left and 84,676.77 for active employees. |
| Overtime | Reported attrition rates for overtime Yes and No were very close: 16.14% and 16.04%, respectively. |
| Satisfaction / balance | Reported results show non-linear patterns across job-satisfaction and work-life-balance scores. |


| Important:  The dataset and analysis are descriptive. Group differences should be treated as signals for further investigation, not proof that salary, overtime, satisfaction, or any other factor caused an employee to leave. |
| --- |


| Component | Role in the project |
| --- | --- |
| Python / Pandas | Data loading, cleaning, transformation, calculations, and analysis. |
| Jupyter Notebook | Reproducible calculations and exploratory charts. |
| SQL | Ten business-oriented queries covering department, role, salary, overtime, satisfaction, work-life balance, absence, income, and experience. |
| Streamlit | Interactive application for presenting selected project metrics and analysis. |
| Power BI | Three-page interactive dashboard for workforce and attrition reporting. |
| GitHub | Version-controlled project repository and portfolio presentation. |
