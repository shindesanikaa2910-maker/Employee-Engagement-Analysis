import os
import pandas as pd
import streamlit as st
import plotly.express as px

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------
st.set_page_config(
    page_title="Employee Intelligence Dashboard",
    page_icon="📊",
    layout="wide"
)

# --------------------------------
# LOAD DATA
# --------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_PATH = os.path.join(
    BASE_DIR,
    "..",
    "outputs",
    "Employee_Engagement_Final_Dataset.csv"
)

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)

    data["Attrition_Status"] = data["Attrition"].map({
        0: "Stayed",
        1: "Left"
    })

    return data

df = load_data()

# --------------------------------
# CUSTOM DESIGN
# --------------------------------
st.markdown("""
<style>
.stApp { background: #F3F6FA; color: #1E293B; }
.block-container { max-width: 1500px; padding-top: 1.5rem; padding-bottom: 2rem; }
[data-testid="stSidebar"] { background: linear-gradient(180deg,#10213A,#173B59); }
[data-testid="stSidebar"] * { color: #F8FAFC; }
[data-testid="stSidebar"] [data-baseweb="tag"] { background: #087F8C; }
h1,h2,h3 { color: #142B49; font-weight: 750; }
[data-testid="stMetric"] {
    background: linear-gradient(145deg,#FFFFFF,#F8FBFF);
    border: 1px solid #DCE6F1; border-radius: 17px;
    padding: 20px; box-shadow: 0 5px 18px rgba(20,43,73,.07);
}
[data-testid="stMetricLabel"] { color: #64748B; font-weight: 650; }
[data-testid="stMetricValue"] { color: #123B5D; font-weight: 800; }
[data-testid="stPlotlyChart"] {
    background: #FFFFFF; border: 1px solid #E1EAF2;
    border-radius: 16px; padding: 8px;
    box-shadow: 0 4px 14px rgba(20,43,73,.05);
}
hr { border-color: #DCE5EF; margin: 1.5rem 0; }
.stDownloadButton button {
    background: #087F8C; color: white; border: 0;
    border-radius: 10px; font-weight: 650;
}
.stDownloadButton button:hover { background: #075D68; color: white; }
.hero-card {
    background: linear-gradient(115deg,#10213A 0%,#155E75 65%,#087F8C 100%);
    padding: 30px 32px; border-radius: 20px; color: white;
    box-shadow: 0 8px 25px rgba(16,29,53,.15);
}
.hero-eyebrow { color:#A7F3D0; font-size:12px; font-weight:750; letter-spacing:2px; }
.hero-title { color:white !important; font-size:32px; line-height:1.15; margin:12px 0 8px; }
.hero-subtitle { color:#E0EDF4; font-size:16px; margin-bottom:0; }
.insight-card {
    background:#FFFFFF; border:1px solid #DFE8F1;
    border-radius:16px; padding:18px 20px;
}
</style>
""", unsafe_allow_html=True)

px.defaults.template = "plotly_white"

# --------------------------------
# PREMIUM DASHBOARD HEADER
# --------------------------------
header_text, header_image = st.columns([2.2, 1], vertical_alignment="center")
with header_text:
    st.markdown("""
    <div class="hero-card">
      <div class="hero-eyebrow">PEOPLE ANALYTICS • HR INTELLIGENCE</div>
      <div class="hero-title">Employee Intelligence Dashboard</div>
      <p class="hero-subtitle">Engagement · Satisfaction · Burnout Risk · Retention</p>
      <p style="color:#A7F3D0;font-size:12px;font-weight:650;letter-spacing:1px;margin-top:18px;margin-bottom:0;">
        HR ANALYTICS CASE STUDY | DATA-DRIVEN WORKFORCE INSIGHTS
      </p>
    </div>
    """, unsafe_allow_html=True)
with header_image:
    st.image(
        "https://images.unsplash.com/photo-1522071820081-009f0129c71c?w=900&auto=format&fit=crop&q=85",
        use_container_width=True
    )

st.write("")
st.divider()

# --------------------------------
# SIDEBAR FILTERS
# --------------------------------
st.sidebar.markdown("""
<div style="padding:8px 0 4px 0;">
  <div style="font-size:12px;letter-spacing:2px;color:#A7F3D0;font-weight:700;">PEOPLE ANALYTICS</div>
  <div style="font-size:24px;font-weight:800;color:white;margin-top:4px;">Workforce Hub</div>
  <div style="font-size:12px;color:#D4E2EC;">Explore your workforce data</div>
</div>
""", unsafe_allow_html=True)
st.sidebar.image(
    "https://images.unsplash.com/photo-1521737711867-e3b97375f902?w=900&auto=format&fit=crop&q=85",
    use_container_width=True
)
st.sidebar.caption("People • Progress • Performance")
st.sidebar.markdown("---")
st.sidebar.subheader("Dashboard Filters")

departments = sorted(df["Department"].dropna().unique())
roles = sorted(df["JobRole"].dropna().unique())

selected_departments = st.sidebar.multiselect(
    "Select Department",
    departments,
    default=departments
)

selected_roles = st.sidebar.multiselect(
    "Select Job Role",
    roles,
    default=roles
)

selected_overtime = st.sidebar.multiselect(
    "Overtime Status",
    sorted(df["OverTime"].dropna().unique()),
    default=sorted(df["OverTime"].dropna().unique())
)

selected_risk = st.sidebar.multiselect(
    "Burnout Risk Level",
    ["Low", "Moderate", "High"],
    default=["Low", "Moderate", "High"]
)

# --------------------------------
# FILTER DATA
# --------------------------------
filtered_df = df[
    (df["Department"].isin(selected_departments))
    & (df["JobRole"].isin(selected_roles))
    & (df["OverTime"].isin(selected_overtime))
    & (df["Burnout_Risk_Level"].isin(selected_risk))
].copy()

# --------------------------------
# HANDLE EMPTY FILTER RESULT
# --------------------------------
if filtered_df.empty:
    st.warning("No employees match the selected filters.")
    st.stop()

# --------------------------------
# KPI CALCULATIONS
# --------------------------------
total_employees = len(filtered_df)

employees_left = int(filtered_df["Attrition"].sum())

attrition_rate = (
    employees_left / total_employees * 100
)

average_engagement = filtered_df[
    "Engagement_Index"
].mean()

high_risk_count = (
    filtered_df["Burnout_Risk_Level"] == "High"
).sum()

high_risk_percentage = (
    high_risk_count / total_employees * 100
)

# --------------------------------
# KPI CARDS
# --------------------------------
st.subheader("Workforce Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Employees",
    f"{total_employees:,}"
)

c2.metric(
    "Attrition Rate",
    f"{attrition_rate:.2f}%"
)

c3.metric(
    "Average Engagement",
    f"{average_engagement:.2f}/100"
)

c4.metric(
    "High Risk Employees",
    f"{high_risk_count:,}",
    f"{high_risk_percentage:.2f}% of workforce"
)

st.divider()

# --------------------------------
# ROW 1: ATTRITION ANALYSIS
# --------------------------------
st.subheader("1. Employee Attrition Analysis")

col1, col2 = st.columns(2)

with col1:
    attrition_counts = (
        filtered_df["Attrition_Status"]
        .value_counts()
        .reset_index()
    )
    attrition_counts.columns = [
        "Status", "Employees"
    ]

    fig = px.pie(
        attrition_counts,
        names="Status",
        values="Employees",
        title="Employee Retention vs Attrition",
        hole=0.55,
        color="Status",
        color_discrete_map={
            "Stayed": "#20A486",
            "Left": "#E76F51"
        }
    )

    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#1B2A41"),
        title_font=dict(color="#1B2A41")
    )

    st.plotly_chart(fig, use_container_width=True)


with col2:
    overtime_data = (
        filtered_df.groupby("OverTime")["Attrition"]
        .mean()
        .mul(100)
        .reset_index()
    )

    overtime_data["Attrition"] = (
        overtime_data["Attrition"].round(2)
    )

    fig = px.bar(
        overtime_data,
        x="OverTime",
        y="Attrition",
        text="Attrition",
        title="Attrition Rate by Overtime",
        labels={
            "OverTime": "Overtime",
            "Attrition": "Attrition Rate (%)"
        },
        color="OverTime",
        color_discrete_sequence=[
            "#E9A23B", "#3976A8"
        ]
    )

    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#1B2A41"),
        title_font=dict(color="#1B2A41")
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------
# ROW 2: DEPARTMENT AND JOB ROLE
# --------------------------------
st.subheader("2. Department and Job Role Analysis")

col3, col4 = st.columns(2)

with col3:
    dept_data = (
        filtered_df.groupby("Department")["Attrition"]
        .mean()
        .mul(100)
        .reset_index()
    )

    dept_data["Attrition"] = dept_data["Attrition"].round(2)

    fig = px.bar(
        dept_data,
        x="Department",
        y="Attrition",
        text="Attrition",
        title="Attrition Rate by Department",
        labels={"Attrition": "Attrition Rate (%)"},
        color="Department"
    )

    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#1B2A41"),
        title_font=dict(color="#1B2A41")
    )

    st.plotly_chart(fig, use_container_width=True)



with col4:
    role_data = (
        filtered_df.groupby("JobRole")["Attrition"]
        .mean()
        .mul(100)
        .reset_index()
        .sort_values("Attrition", ascending=True)
    )

    fig = px.bar(
        role_data,
        x="Attrition",
        y="JobRole",
        orientation="h",
        title="Attrition Rate by Job Role",
        labels={"Attrition": "Attrition Rate (%)"},
        color="Attrition",
        color_continuous_scale="Oranges"
    )

    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#1B2A41"),
        title_font=dict(color="#1B2A41")
    )

    st.plotly_chart(fig, use_container_width=True)

    

# --------------------------------
# ROW 3: ENGAGEMENT AND RISK
# --------------------------------
st.subheader("3. Engagement and Burnout Risk Analysis")

col5, col6 = st.columns(2)

with col5:
    engagement_data = (
        filtered_df.groupby("Attrition_Status")[
            "Engagement_Index"
        ]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        engagement_data,
        x="Attrition_Status",
        y="Engagement_Index",
        text="Engagement_Index",
        title="Average Engagement by Attrition Status",
        labels={
            "Attrition_Status": "Employee Status",
            "Engagement_Index": "Engagement Score"
        },
        color="Attrition_Status",
        color_discrete_map={
            "Stayed": "#20A486",
            "Left": "#E76F51"
        }
    )

    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#1B2A41"),
        title_font=dict(color="#1B2A41")
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        key="engagement_attrition_chart"
    )



with col6:
    risk_data = (
        filtered_df["Burnout_Risk_Level"]
        .value_counts()
        .reindex(["Low", "Moderate", "High"], fill_value=0)
        .rename_axis("Risk Level")
        .reset_index(name="Employees")
    )

    fig = px.bar(
        risk_data,
        x="Risk Level",
        y="Employees",
        text="Employees",
        title="Burnout Risk Distribution",
        color="Risk Level",
        color_discrete_map={
            "Low": "#20A486",
            "Moderate": "#E9A23B",
            "High": "#E76F51"
        }
    )

    fig.update_layout(
         template="plotly_white",
         paper_bgcolor="#FFFFFF",
         plot_bgcolor="#FFFFFF",
         font=dict(color="#1B2A41"),
         title_font=dict(color="#1B2A41")
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------
# ROW 4: SATISFACTION
# --------------------------------
st.subheader("4. Employee Satisfaction Analysis")

satisfaction_columns = [
    "JobSatisfaction",
    "EnvironmentSatisfaction",
    "RelationshipSatisfaction",
    "WorkLifeBalance"
]

satisfaction_data = (
    filtered_df[satisfaction_columns]
    .mean()
    .reset_index()
)

satisfaction_data.columns = [
    "Indicator", "Average Score"
]

fig = px.bar(
    satisfaction_data,
    x="Indicator",
    y="Average Score",
    text="Average Score",
    title="Average Employee Satisfaction Indicators",
    color="Average Score",
    color_continuous_scale="Teal"
)

fig.update_layout(
    template="plotly_white",
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#FFFFFF",
    font=dict(color="#1B2A41"),
    title_font=dict(color="#1B2A41")
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------
# ROW 5: HR INSIGHTS
# --------------------------------
st.subheader("5. HR Insights and Recommendations")

st.markdown("""
**Recommended HR actions based on the observed patterns:**

- Review overtime distribution and workload allocation.
- Strengthen onboarding and employee support during the first two years.
- Investigate retention challenges in Sales Representative roles.
- Conduct regular job satisfaction and work-life balance surveys.
- Review career development, compensation and promotion opportunities.
- Provide additional support to employee groups showing multiple risk indicators.

These are suggested areas for further investigation, not conclusions about individual employees.
""")

# --------------------------------
# EMPLOYEE DATA TABLE
# --------------------------------
st.subheader("6. Filtered Employee Data")

display_columns = [
    "Age",
    "Department",
    "JobRole",
    "MonthlyIncome",
    "OverTime",
    "JobSatisfaction",
    "WorkLifeBalance",
    "Engagement_Index",
    "Burnout_Risk_Level",
    "Attrition_Status"
]

st.dataframe(
    filtered_df[display_columns],
    use_container_width=True,
    hide_index=True
)

# --------------------------------
# DOWNLOAD FILTERED DATA
# --------------------------------
csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "⬇️ Download Filtered Employee Data",
    data=csv_data,
    file_name="Filtered_Employee_Analysis.csv",
    mime="text/csv"
)

st.divider()

st.caption(
    "Employee Intelligence Dashboard | HR Analytics Case Study"
)

st.caption(
    "Note: The engagement index and burnout-risk score are "
    "project-defined analytical indicators, not validated "
    "psychological or medical assessments. Dataset provenance "
    "should be verified before attributing records to a specific company."
)