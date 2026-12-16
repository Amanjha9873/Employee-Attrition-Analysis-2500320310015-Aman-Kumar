\# SOFTWARE REQUIREMENTS SPECIFICATION (SRS)



\## Project Title: Employee Attrition Analysis



\*\*Version:\*\* 1.0  

\*\*Project Type:\*\* Data Analytics  

\*\*Dataset:\*\* Synthetic HR Employee Dataset



\---



\## 1. Introduction



\### 1.1 Purpose



The purpose of this project is to analyze employee attrition patterns using data analytics techniques. The project will help understand the factors associated with employees leaving an organization, such as salary, department, job role, job satisfaction, overtime, and years of service.



\### 1.2 Project Scope



The system will generate, clean, process, and analyze synthetic employee data. It will calculate important HR metrics and present the findings through visualizations and interactive dashboards.



The project will use Python, Excel, SQLite, Power BI, and Streamlit.



\### 1.3 Intended Audience



\- HR Managers

\- Business Analysts

\- Data Analysts

\- Project Evaluators

\- Students and Researchers



\---



\## 2. Overall Description



\### 2.1 Users



| User | Description |

|---|---|

| HR Manager | Uses dashboards to understand employee attrition patterns. |

| Data Analyst | Cleans, processes, and analyzes employee data. |

| Project Administrator | Manages project files, datasets, and database. |

| Management | Reviews KPIs and analytical findings. |



\### 2.2 Assumptions



1\. The project will use approximately 1,500 synthetic employee records.

2\. Each employee will have a unique Employee ID.

3\. The dataset will contain employee information such as age, department, salary, job role, satisfaction, and attrition status.

4\. Synthetic data will be used instead of confidential company employee records.

5\. The dataset will contain selected data-quality issues for cleaning practice.

6\. All analysis will be based on the available dataset.



\### 2.3 Constraints



1\. The project will use only synthetic employee data.

2\. Analysis accuracy will depend on the quality of the generated dataset.

3\. Power BI Desktop and Python environments must be available.

4\. The project will not connect directly to any organization's HR system.

5\. The project will not automatically predict actual employee resignations.

6\. Dashboard performance will depend on the available system resources.



\---



\## 3. Functional Requirements



Functional requirements describe what the system must do.



| ID | Requirement | Priority |

|---|---|---|

| FR1 | The system shall generate approximately 1,500 synthetic employee records using Python. | High |

| FR2 | The system shall include employee attributes such as age, gender, department, job role, salary, satisfaction, overtime, and tenure. | High |

| FR3 | The system shall introduce selected data-quality issues into the raw dataset. | Medium |

| FR4 | The system shall identify and handle missing values, duplicate records, invalid values, and inconsistent text formats. | High |

| FR5 | The system shall maintain a data-quality log showing the issues identified and rows affected by cleaning operations. | High |

| FR6 | The system shall store cleaned employee data in CSV format. | High |

| FR7 | The system shall create an SQLite database and load cleaned employee data into appropriate tables. | High |

| FR8 | The system shall execute SQL queries to answer the defined business questions. | High |

| FR9 | The system shall calculate employee attrition rate and other HR KPIs. | High |

| FR10 | The system shall generate charts showing attrition patterns across different employee categories. | High |

| FR11 | The system shall provide an interactive Power BI dashboard for HR analysis. | High |

| FR12 | The system shall provide a Streamlit dashboard with interactive filters. | Medium |

| FR13 | The system shall allow users to explore attrition patterns based on department, job role, salary, age, and tenure. | High |

| FR14 | The system shall export analytical results and KPI summaries into suitable file formats. | Medium |



\---



\## 4. Non-Functional Requirements



Non-functional requirements describe how the system should perform.



| ID | Requirement | Measurement |

|---|---|---|

| NFR1 | Performance | The system should process 1,500 employee records within 10 seconds on the target development machine, excluding dashboard startup. |

| NFR2 | Data Accuracy | Calculated KPI values must match independently verified calculations on the cleaned dataset. |

| NFR3 | Reliability | The cleaning and analysis scripts should execute without unexpected errors on valid project inputs. |

| NFR4 | Usability | Dashboard users should be able to access major KPIs and charts without technical knowledge. |

| NFR5 | Maintainability | Python scripts should use meaningful names, functions where appropriate, and explanatory comments. |

| NFR6 | Data Integrity | Employee IDs must be unique in the final cleaned employee table. |

| NFR7 | Compatibility | The project should work with supported Python, SQLite, Excel, Power BI Desktop, and Streamlit environments. |

| NFR8 | Reproducibility | Synthetic dataset generation must use a fixed random seed to produce repeatable results. |

| NFR9 | Privacy | The project must use synthetic data and must not require real employee personal information. |



\---



\## 5. Data Requirements



\### 5.1 Dataset Description



The project will use a synthetic HR employee dataset containing approximately 1,500 employee records.



\### 5.2 Employee Data Fields



| Field | Data Type | Description |

|---|---|---|

| EmployeeID | Integer | Unique employee identifier. |

| Age | Integer | Age of the employee. |

| Gender | Text | Gender category. |

| Department | Text | Department in which the employee works. |

| JobRole | Text | Employee's job position. |

| MonthlyIncome | Decimal | Monthly employee salary. |

| JobSatisfaction | Integer | Job satisfaction rating (1–4). |

| WorkLifeBalance | Integer | Work-life balance rating (1–4). |

| OverTime | Text | Whether the employee works overtime (Yes/No). |

| YearsAtCompany | Integer | Number of years spent at the organization. |

| TotalWorkingYears | Integer | Total professional work experience. |

| Attrition | Text | Whether the employee has left (Yes/No). |



\### 5.3 Data Quality Requirements



The raw dataset will contain controlled data-quality problems:



\- Duplicate employee records.

\- Missing values in selected columns.

\- Invalid age, salary, or rating values.

\- Inconsistent department and job-role text formats.



The cleaning process must identify and document these problems before producing the final cleaned dataset.



\---



\## 6. Acceptance Criteria



The project will be considered complete when the following conditions are satisfied.



| ID | Acceptance Criteria | Verification |

|---|---|---|

| AC1 | Approximately 1,500 synthetic employee records are generated. | Check raw CSV row count. |

| AC2 | All required employee fields are available. | Validate dataset columns. |

| AC3 | Injected data-quality issues are identified and documented. | Review cleaning log. |

| AC4 | Cleaned employee records have unique Employee IDs. | Check duplicate Employee IDs. |

| AC5 | Cleaned CSV files are successfully loaded into SQLite. | Run database queries. |

| AC6 | All five business questions are answered using SQL and analysis. | Review query results and insights. |

| AC7 | Required HR KPIs are calculated correctly. | Compare with independent calculations. |

| AC8 | At least four analytical charts are generated successfully. | Verify PNG files. |

| AC9 | Power BI dashboard contains the required KPIs, visuals, and filters. | Test dashboard interactions. |

| AC10 | Streamlit dashboard displays KPIs and charts correctly. | Run and test the application. |

| AC11 | Project documentation and source code are available in GitHub. | Review repository structure. |



\---



\## 7. Conclusion



This SRS document defines the functional, non-functional, and data requirements for the Employee Attrition Analysis project.



The project will use synthetic HR data and data analytics tools to identify employee attrition patterns, calculate HR metrics, and develop interactive dashboards.



The final system will demonstrate an end-to-end data analytics workflow, from synthetic data generation to cleaning, SQL analysis, visualization, and reporting.

