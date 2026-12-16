import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Employee Attrition Analytics",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "sql" / "results"

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.block-container {
    padding-top: 1.5rem;
}
[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
}

[data-testid="stMetric"] {
    background-color: #ffffff !important;
    padding: 20px !important;
    border-radius: 12px !important;
    border: 1px solid #d1d5db !important;
}

[data-testid="stMetric"] label,
[data-testid="stMetric"] label *,
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] *,
[data-testid="stMetricDelta"],
[data-testid="stMetricDelta"] * {
    color: #111827 !important;
    opacity: 1 !important;
}

</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    data = {}
    for i in range(1, 11):
        path = RESULTS_DIR / f"query_{i}.csv"
        if not path.exists():
            raise FileNotFoundError(f"Missing file: {path}")
        data[i] = pd.read_csv(path)
    return data

try:
    data = load_data()
except Exception as e:
    st.error(f"Unable to load SQL results: {e}")
    st.stop()

# HEADER
st.title("📊 Employee Attrition Analytics")
st.caption("HCL Project | Workforce Insights & Retention Analysis")

st.divider()

# SIDEBAR
st.sidebar.title("Dashboard Filters")

department_df = data[1]
role_df = data[2]

departments = ["All"] + sorted(department_df["Department"].dropna().unique().tolist())
selected_department = st.sidebar.selectbox("Department", departments)

roles = ["All"] + sorted(role_df["JobRole"].dropna().unique().tolist())
selected_role = st.sidebar.selectbox("Job Role", roles)

# FILTER DATA
filtered_department = department_df.copy()
filtered_role = role_df.copy()

if selected_department != "All":
    filtered_department = filtered_department[
        filtered_department["Department"] == selected_department
    ]

if selected_role != "All":
    filtered_role = filtered_role[
        filtered_role["JobRole"] == selected_role
    ]

# OVERVIEW
st.header("Business Overview")

# Calculate overall KPIs from complete employee dataset
overview_df = pd.read_csv("sql/results/query_2.csv")

total_employees = int(overview_df["TotalEmployees"].sum())
employees_left = int(overview_df["EmployeesLeft"].sum())
employees_stayed = total_employees - employees_left
attrition_rate = (employees_left / total_employees * 100) if total_employees else 0

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Employees", f"{total_employees:,}")
c2.metric("Employees Left", f"{employees_left:,}")
c3.metric("Employees Stayed", f"{employees_stayed:,}")
c4.metric("Attrition Rate", f"{attrition_rate:.2f}%")

st.divider()

# DEPARTMENT ANALYSIS
st.header("1. Department Analysis")

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        filtered_department,
        x="Department",
        y="AttritionRate",
        color="Department",
        title="Department-wise Attrition Rate",
        text_auto=".2f"
    )
    fig.update_layout(showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.bar(
        filtered_department,
        x="Department",
        y=["TotalEmployees", "EmployeesLeft"],
        title="Employee Count vs Employees Left",
        barmode="group"
    )
    st.plotly_chart(fig, use_container_width=True)

# JOB ROLE
st.header("2. Job Role Analysis")

fig = px.bar(
    filtered_role,
    x="JobRole",
    y="AttritionRate",
    color="AttritionRate",
    title="Job Role-wise Attrition Rate",
    text_auto=".2f"
)
st.plotly_chart(fig, use_container_width=True)

# SALARY
st.header("3. Salary Analysis")

salary_df = data[3]

fig = px.bar(
    salary_df,
    x="SalaryCategory",
    y="AttritionRate",
    color="SalaryCategory",
    title="Salary Category vs Attrition Rate",
    text_auto=".2f"
)
fig.update_layout(showlegend=False)
st.plotly_chart(fig, use_container_width=True)

# OVERTIME
st.header("4. Overtime Analysis")

overtime_df = data[4]

fig = px.bar(
    overtime_df,
    x="OverTime",
    y="AttritionRate",
    color="OverTime",
    title="Overtime vs Employee Attrition",
    text_auto=".2f"
)
st.plotly_chart(fig, use_container_width=True)

# JOB SATISFACTION
st.header("5. Job Satisfaction Analysis")

satisfaction_df = data[5]

fig = px.bar(
    satisfaction_df,
    x="JobSatisfaction",
    y="AttritionRate",
    color="AttritionRate",
    title="Job Satisfaction vs Attrition",
    text_auto=".2f"
)
st.plotly_chart(fig, use_container_width=True)

# WORK LIFE BALANCE
st.header("6. Work-Life Balance")

balance_df = data[6]

fig = px.bar(
    balance_df,
    x="WorkLifeBalance",
    y="AttritionRate",
    color="AttritionRate",
    title="Work-Life Balance vs Attrition",
    text_auto=".2f"
)
st.plotly_chart(fig, use_container_width=True)

# ABSENCE
st.header("7. Employee Absence Analysis")

absence_df = data[7]

fig = px.bar(
    absence_df,
    x="AbsenceCategory",
    y="AttritionRate",
    color="AbsenceCategory",
    title="Absence Category vs Attrition",
    text_auto=".2f"
)
st.plotly_chart(fig, use_container_width=True)

# INCOME
st.header("8. Income Analysis")

income_df = data[8]

fig = px.bar(
    income_df,
    x="Attrition",
    y="AverageMonthlyIncome",
    color="Attrition",
    title="Average Monthly Income: Employees Who Stayed vs Left",
    text_auto=".2f"
)
st.plotly_chart(fig, use_container_width=True)

# EXPERIENCE
st.header("9. Experience Analysis")

experience_df = data[10]

fig = px.bar(
    experience_df,
    x="ExperienceCategory",
    y="AttritionRate",
    color="ExperienceCategory",
    title="Experience Category vs Attrition",
    text_auto=".2f"
)
st.plotly_chart(fig, use_container_width=True)

# DATA TABLES
st.divider()
st.header("10. SQL Analysis Results")

with st.expander("View Department Data"):
    st.dataframe(department_df, use_container_width=True)

with st.expander("View Job Role Data"):
    st.dataframe(role_df, use_container_width=True)

with st.expander("View Salary Data"):
    st.dataframe(salary_df, use_container_width=True)

with st.expander("View All SQL Results"):
    for i, df in data.items():
        st.subheader(f"SQL Query {i}")
        st.dataframe(df, use_container_width=True)

# DOWNLOAD
st.divider()

csv = department_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Department Analysis CSV",
    csv,
    "department_analysis.csv",
    "text/csv"
)

st.caption("Employee Attrition Analysis | HCL Project")
st.caption("Note: These findings describe associations and do not establish causation.")
