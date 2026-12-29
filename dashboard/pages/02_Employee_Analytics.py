import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Employee Analytics | HR Intelligence",
    page_icon="👥",
    layout="wide"
)

# ============================================================
# LOAD DATA
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_PATH = BASE_DIR / "data" / "processed" / "employee_attrition_cleaned.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    df.columns = df.columns.str.lower().str.strip()
    return df

try:
    df = load_data()
except FileNotFoundError:
    st.error(f"Dataset not found: {DATA_PATH}")
    st.stop()

# ============================================================
# PREMIUM ASTRA THEME
# ============================================================

st.html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

:root {
    --bg: #060b16;
    --panel: #0d192b;
    --panel-light: #12233b;
    --blue: #42a5ff;
    --cyan: #55d6ff;
    --text: #f1f6ff;
    --muted: #91a5c1;
    --border: rgba(105, 170, 255, 0.17);
}

/* MAIN APPLICATION */

.stApp {
    background:
        radial-gradient(ellipse at 12% 0%, rgba(25, 91, 160, 0.20), transparent 32%),
        radial-gradient(ellipse at 90% 35%, rgba(16, 85, 140, 0.10), transparent 35%),
        linear-gradient(145deg, #050a14 0%, #091426 48%, #050b17 100%);
    color: var(--text);
    font-family: 'Inter', sans-serif;
}

.block-container {
    max-width: 1600px !important;
    padding-top: 4.5rem !important;
    padding-bottom: 3rem !important;
}

/* REMOVE UNNECESSARY TOP BORDER */

header[data-testid="stHeader"] {
    background: rgba(5, 11, 22, 0.88);
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background:
        linear-gradient(180deg, #0d1b30 0%, #081321 100%) !important;
    border-right: 1px solid rgba(75, 160, 255, 0.20);
}

[data-testid="stSidebar"] > div {
    padding-top: 1.5rem;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #dceaff;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #ffffff !important;
}

/* SIDEBAR INPUTS */

[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: #142741 !important;
    border: 1px solid #29496d !important;
    border-radius: 9px !important;
}

[data-testid="stSidebar"] [data-baseweb="tag"] {
    background: #1765a9 !important;
}

[data-testid="stSidebar"] [data-baseweb="tag"] span {
    color: #ffffff !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] svg {
    color: #ffffff !important;
    fill: #ffffff !important;
}

/* SIDEBAR BUTTON */

[data-testid="stSidebar"] .stButton button {
    background: #142943 !important;
    color: #ffffff !important;
    border: 1px solid #31577f !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
    transition: 0.2s ease;
}

[data-testid="stSidebar"] .stButton button:hover {
    background: #1b4169 !important;
    border-color: #58aaff !important;
}

/* HERO SECTION */

.hero {
    position: relative;
    overflow: hidden;
    padding: 43px 46px;
    border-radius: 23px;
    background:
        radial-gradient(circle at 85% 15%, rgba(58, 155, 255, 0.23), transparent 30%),
        linear-gradient(115deg, #10223c 0%, #15395e 55%, #0b1b31 100%);
    border: 1px solid rgba(105, 180, 255, 0.28);
    box-shadow:
        0 18px 55px rgba(0, 0, 0, 0.30),
        inset 0 1px 0 rgba(255, 255, 255, 0.05);
    margin-bottom: 34px;
}

.hero::after {
    content: "";
    position: absolute;
    width: 240px;
    height: 240px;
    right: -70px;
    top: -100px;
    border-radius: 50%;
    border: 1px solid rgba(115, 193, 255, 0.18);
    box-shadow:
        0 0 0 28px rgba(115, 193, 255, 0.025),
        0 0 0 58px rgba(115, 193, 255, 0.018);
}

.hero-label {
    color: #65c4ff;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 4px;
    margin-bottom: 17px;
}

.hero-title {
    color: #ffffff;
    font-size: 39px;
    font-weight: 900;
    letter-spacing: -1.3px;
    margin-bottom: 12px;
}

.hero-subtitle {
    color: #c1d5ec;
    font-size: 13px;
    line-height: 1.9;
    max-width: 760px;
}

/* SECTION HEADINGS */

.section-title {
    display: flex;
    align-items: center;
    gap: 12px;
    color: #f4f8ff;
    font-size: 19px;
    font-weight: 800;
    letter-spacing: 0.4px;
    margin-top: 29px;
    margin-bottom: 7px;
}

.section-subtitle {
    color: #8fa6c4;
    font-size: 12px;
    line-height: 1.7;
    margin-bottom: 19px;
}

/* KPI CARDS */

div[data-testid="stMetric"] {
    position: relative;
    overflow: hidden;
    background:
        linear-gradient(145deg, rgba(20, 43, 72, 0.97), rgba(10, 25, 44, 0.97)) !important;
    border: 1px solid rgba(80, 160, 255, 0.23);
    border-radius: 17px;
    padding: 23px 21px;
    min-height: 126px;
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.20);
    transition: 0.25s ease;
}

div[data-testid="stMetric"]:hover {
    border-color: rgba(83, 178, 255, 0.58);
    transform: translateY(-3px);
    box-shadow: 0 13px 32px rgba(0, 100, 210, 0.12);
}

div[data-testid="stMetricLabel"] p {
    color: #9db8d9 !important;
    font-size: 11px !important;
    font-weight: 700 !important;
    letter-spacing: 0.7px;
}

div[data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-size: 28px !important;
    font-weight: 900 !important;
    letter-spacing: -0.6px;
}

div[data-testid="stMetricDelta"] {
    color: #65c5ff !important;
}

/* CHART CONTAINERS */

div[data-testid="stPlotlyChart"] {
    background:
        linear-gradient(145deg, rgba(17, 34, 56, 0.88), rgba(9, 22, 39, 0.92));
    border: 1px solid rgba(88, 163, 235, 0.17);
    border-radius: 17px;
    padding: 12px 10px 7px 10px;
    box-shadow: 0 9px 27px rgba(0, 0, 0, 0.16);
    transition: border-color 0.25s ease, transform 0.25s ease;
}

div[data-testid="stPlotlyChart"]:hover {
    border-color: rgba(88, 170, 255, 0.42);
    transform: translateY(-2px);
}

/* BUTTONS */

.stButton button,
.stDownloadButton button {
    background: linear-gradient(120deg, #1479d0, #14539b) !important;
    color: #ffffff !important;
    border: 1px solid #398fdc !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
    min-height: 40px;
    transition: 0.2s ease;
}

.stButton button p,
.stDownloadButton button p {
    color: #ffffff !important;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: linear-gradient(120deg, #238ee8, #1768b5) !important;
    border-color: #7bc7ff !important;
    box-shadow: 0 5px 17px rgba(32, 139, 230, 0.22);
}

/* EXPANDER */

[data-testid="stExpander"] {
    background: linear-gradient(145deg, #10233b, #0b192c) !important;
    border: 1px solid rgba(88, 163, 235, 0.24) !important;
    border-radius: 14px !important;
}

[data-testid="stExpander"] summary {
    color: #ffffff !important;
    font-weight: 700;
}

/* DATAFRAME */

[data-testid="stDataFrame"] {
    border: 1px solid rgba(88, 163, 235, 0.20);
    border-radius: 12px;
}

/* ALERTS */

[data-testid="stAlert"] {
    background: #132944 !important;
    color: #ffffff !important;
    border: 1px solid rgba(88, 170, 255, 0.25);
    border-radius: 12px;
}

/* DIVIDERS */

hr {
    border-color: rgba(105, 170, 255, 0.17) !important;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #849bb8;
    font-size: 10px;
    letter-spacing: 0.5px;
    line-height: 2;
    padding: 29px 10px;
    border-top: 1px solid rgba(88, 163, 235, 0.17);
    margin-top: 42px;
}

/* RESPONSIVE */

@media (max-width: 768px) {
    .block-container {
        padding-top: 1.5rem !important;
    }

    .hero {
        padding: 27px 24px;
    }

    .hero-title {
        font-size: 28px;
    }

    .section-title {
        font-size: 16px;
    }

    div[data-testid="stMetric"] {
        padding: 15px;
    }

    div[data-testid="stMetricValue"] {
        font-size: 22px !important;
    }
}

/* ==================================================
   HIGH-CONTRAST TEXT - BRIGHT WHITE
   ================================================== */

/* Main page text */
.stApp,
.stApp p,
.stApp label,
.stApp span,
.stApp li,
.stApp small {
    color: #FFFFFF !important;
}

/* All headings */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.section-title {
    color: #FFFFFF !important;
    font-weight: 800 !important;
}

/* Section descriptions */
.section-subtitle,
.hero-subtitle {
    color: #FFFFFF !important;
    opacity: 1 !important;
}

/* Hero text */
.hero-label {
    color: #FFFFFF !important;
}

.hero-title {
    color: #FFFFFF !important;
}

/* KPI labels and values */
div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] p,
div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] * {
    color: #FFFFFF !important;
}

/* Sidebar text */
[data-testid="stSidebar"] *,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span {
    color: #FFFFFF !important;
}

/* Chart text */
.js-plotly-plot .plotly text {
    fill: #FFFFFF !important;
}

.js-plotly-plot .gtitle {
    fill: #FFFFFF !important;
}

/* Expander and table headings */
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary span {
    color: #FFFFFF !important;
}

/* Footer */
.footer {
    color: #FFFFFF !important;
    opacity: 1 !important;
}

/* Input text */
[data-baseweb="select"] *,
[data-baseweb="input"] input {
    color: #FFFFFF !important;
}

</style>
""")

# ============================================================
# CHART CONFIGURATION
# ============================================================

CHART_TEMPLATE = "plotly_dark"

def style_chart(fig, height=350):
    fig.update_layout(
        template=CHART_TEMPLATE,
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter", color="#dceaff", size=11),
        title=dict(
            font=dict(size=15, color="#ffffff"),
            x=0.03,
            xanchor="left"
        ),
        margin=dict(l=20, r=20, t=60, b=30),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#dceaff")
        ),
        hoverlabel=dict(
            bgcolor="#142b48",
            bordercolor="#42a5ff",
            font=dict(color="#ffffff", family="Inter")
        )
    )

    fig.update_xaxes(
        gridcolor="rgba(150,180,220,0.09)",
        zerolinecolor="rgba(150,180,220,0.10)"
    )

    fig.update_yaxes(
        gridcolor="rgba(150,180,220,0.09)",
        zerolinecolor="rgba(150,180,220,0.10)"
    )

    return fig

# ============================================================
# SIDEBAR FILTERS
# ============================================================

st.sidebar.markdown("## EMPLOYEE FILTERS")
st.sidebar.caption("Customize your workforce analysis")

filtered_df = df.copy()

filter_columns = [
    ("department", "Department"),
    ("gender", "Gender"),
    ("attrition", "Attrition"),
    ("overtime", "Overtime"),
    ("jobrole", "Job Role")
]

for column, label in filter_columns:
    if column in filtered_df.columns:
        values = sorted(filtered_df[column].dropna().unique().tolist())

        selected = st.sidebar.multiselect(
            label,
            options=values,
            default=values,
            key=f"employee_analytics_{column}"
        )

        filtered_df = filtered_df[filtered_df[column].isin(selected)]

if st.sidebar.button("Clear All Filters", use_container_width=True):
    for column, _ in filter_columns:
        st.session_state[f"employee_analytics_{column}"] = (
            sorted(df[column].dropna().unique().tolist())
            if column in df.columns else []
        )
    st.rerun()

st.sidebar.divider()
st.sidebar.caption("HR INTELLIGENCE SYSTEM")
st.sidebar.caption("Employee Analytics | Page 02")

# ============================================================
# HERO SECTION
# ============================================================

st.html("""
<div class="hero">
    <div class="hero-label">PEOPLE ANALYTICS &nbsp; / &nbsp; WORKFORCE INSIGHTS</div>
    <div class="hero-title">Employee Analytics</div>
    <div class="hero-subtitle">
        Explore workforce demographics, compensation patterns,
        employee satisfaction, job roles and workplace behaviour.
        Discover the patterns behind employee attrition.
    </div>
</div>
""")

# ============================================================
# FILTERED DATA VALIDATION
# ============================================================

if filtered_df.empty:
    st.warning("No employees match the selected filters. Please change your filters.")
    st.stop()

# ============================================================
# WORKFORCE KPI SECTION
# ============================================================

st.markdown('<div class="section-title">WORKFORCE SNAPSHOT</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="section-subtitle">Key employee statistics based on your selected filters.</div>',
    unsafe_allow_html=True
)

total = len(filtered_df)
left = (filtered_df["attrition"] == "Yes").sum()
stayed = (filtered_df["attrition"] == "No").sum()
attrition_rate = (left / total * 100) if total else 0

avg_age = filtered_df["age"].mean()
avg_income = filtered_df["monthlyincome"].mean()
avg_tenure = filtered_df["yearsatcompany"].mean()

k1, k2, k3, k4 = st.columns(4)

k1.metric("TOTAL EMPLOYEES", f"{total:,}")
k2.metric("AVERAGE AGE", f"{avg_age:.1f} years")
k3.metric("AVERAGE MONTHLY INCOME", f"{avg_income:,.0f}")
k4.metric("ATTRITION RATE", f"{attrition_rate:.2f}%")

st.divider()

# ============================================================
# SECTION 1 - DEMOGRAPHICS
# ============================================================

st.markdown('<div class="section-title">01 / EMPLOYEE DEMOGRAPHICS</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="section-subtitle">Understand the age and gender composition of the workforce.</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    age_data = filtered_df.copy()

    age_data["age_group"] = pd.cut(
        age_data["age"],
        bins=[17, 25, 35, 45, 55, 65, 100],
        labels=["18–25", "26–35", "36–45", "46–55", "56–65", "65+"]
    )

    age_counts = (
        age_data.groupby("age_group", observed=False)
        .size()
        .reset_index(name="employees")
    )

    fig = px.bar(
        age_counts,
        x="age_group",
        y="employees",
        title="Employee Age Distribution",
        text="employees",
        color="employees",
        color_continuous_scale="Blues"
    )

    fig.update_traces(textposition="outside")
    st.plotly_chart(style_chart(fig), use_container_width=True)

with col2:
    gender_counts = (
        filtered_df["gender"]
        .value_counts()
        .reset_index()
    )

    gender_counts.columns = ["gender", "employees"]

    fig = px.pie(
        gender_counts,
        names="gender",
        values="employees",
        title="Workforce Gender Distribution",
        hole=0.62,
        color_discrete_sequence=["#2589e8", "#48c6ef"]
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    st.plotly_chart(style_chart(fig), use_container_width=True)

# ============================================================
# SECTION 2 - DEPARTMENT AND JOB ROLE
# ============================================================

st.markdown('<div class="section-title">02 / DEPARTMENT & JOB ROLE</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="section-subtitle">Compare workforce size and employee attrition across organizational roles.</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    department_data = (
        filtered_df.groupby("department")
        .size()
        .reset_index(name="employees")
        .sort_values("employees", ascending=True)
    )

    fig = px.bar(
        department_data,
        x="employees",
        y="department",
        orientation="h",
        title="Employees by Department",
        text="employees",
        color="employees",
        color_continuous_scale="Blues"
    )

    fig.update_traces(textposition="outside")
    st.plotly_chart(style_chart(fig), use_container_width=True)

with col2:
    role_data = (
        filtered_df.groupby("jobrole")
        .size()
        .reset_index(name="employees")
        .sort_values("employees", ascending=True)
    )

    fig = px.bar(
        role_data,
        x="employees",
        y="jobrole",
        orientation="h",
        title="Employees by Job Role",
        text="employees",
        color="employees",
        color_continuous_scale="Teal"
    )

    fig.update_traces(textposition="outside")
    st.plotly_chart(style_chart(fig, height=430), use_container_width=True)

# ============================================================
# SECTION 3 - COMPENSATION
# ============================================================

st.markdown('<div class="section-title">03 / COMPENSATION INSIGHTS</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="section-subtitle">Analyze monthly income patterns across departments and job levels.</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    income_data = (
        filtered_df.groupby("department")["monthlyincome"]
        .mean()
        .reset_index()
        .sort_values("monthlyincome", ascending=False)
    )

    fig = px.bar(
        income_data,
        x="department",
        y="monthlyincome",
        title="Average Monthly Income by Department",
        text_auto=".0f",
        color="monthlyincome",
        color_continuous_scale="Blues"
    )

    st.plotly_chart(style_chart(fig), use_container_width=True)

with col2:
    fig = px.box(
        filtered_df,
        x="attrition",
        y="monthlyincome",
        color="attrition",
        title="Monthly Income Distribution by Attrition",
        color_discrete_map={
            "Yes": "#ef6262",
            "No": "#2589e8"
        }
    )

    st.plotly_chart(style_chart(fig), use_container_width=True)

# ============================================================
# SECTION 4 - EMPLOYEE SATISFACTION
# ============================================================

st.markdown('<div class="section-title">04 / EMPLOYEE SATISFACTION</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="section-subtitle">Explore job satisfaction and work-life balance patterns.</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    satisfaction_data = (
        filtered_df.groupby("jobsatisfaction")
        .size()
        .reset_index(name="employees")
    )

    fig = px.bar(
        satisfaction_data,
        x="jobsatisfaction",
        y="employees",
        title="Job Satisfaction Distribution",
        text="employees",
        color="jobsatisfaction",
        color_continuous_scale="Blues"
    )

    fig.update_layout(xaxis_title="Job Satisfaction (1–4)")
    fig.update_traces(textposition="outside")

    st.plotly_chart(style_chart(fig), use_container_width=True)

with col2:
    balance_data = (
        filtered_df.groupby("worklifebalance")
        .size()
        .reset_index(name="employees")
    )

    fig = px.bar(
        balance_data,
        x="worklifebalance",
        y="employees",
        title="Work-Life Balance Distribution",
        text="employees",
        color="worklifebalance",
        color_continuous_scale="Teal"
    )

    fig.update_layout(xaxis_title="Work-Life Balance (1–4)")
    fig.update_traces(textposition="outside")

    st.plotly_chart(style_chart(fig), use_container_width=True)

# ============================================================
# SECTION 5 - EXPERIENCE AND OVERTIME
# ============================================================

st.markdown('<div class="section-title">05 / EXPERIENCE & WORKPLACE BEHAVIOUR</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="section-subtitle">Examine employee tenure and overtime patterns.</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    experience_data = (
        filtered_df.groupby("yearsatcompany")["attrition"]
        .apply(lambda x: (x == "Yes").mean() * 100)
        .reset_index(name="attrition_rate")
    )

    fig = px.line(
        experience_data,
        x="yearsatcompany",
        y="attrition_rate",
        title="Attrition Rate by Years at Company",
        markers=True
    )

    fig.update_traces(
        line=dict(color="#39a9ff", width=3),
        marker=dict(size=7, color="#55d6ff")
    )

    fig.update_layout(
        xaxis_title="Years at Company",
        yaxis_title="Attrition Rate (%)"
    )

    st.plotly_chart(style_chart(fig), use_container_width=True)

with col2:
    overtime_data = (
        filtered_df.groupby("overtime")["attrition"]
        .apply(lambda x: (x == "Yes").mean() * 100)
        .reset_index(name="attrition_rate")
    )

    fig = px.bar(
        overtime_data,
        x="overtime",
        y="attrition_rate",
        title="Attrition Rate by Overtime",
        text_auto=".2f",
        color="overtime",
        color_discrete_map={
            "Yes": "#ef6262",
            "No": "#2589e8"
        }
    )

    fig.update_layout(
        xaxis_title="Overtime",
        yaxis_title="Attrition Rate (%)"
    )

    st.plotly_chart(style_chart(fig), use_container_width=True)

# ============================================================
# DATA EXPLORER
# ============================================================

st.divider()

st.markdown('<div class="section-title">WORKFORCE DATA EXPLORER</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="section-subtitle">Review the employee records currently included in your analysis.</div>',
    unsafe_allow_html=True
)

with st.expander("VIEW FILTERED EMPLOYEE RECORDS"):
    st.dataframe(
        filtered_df,
        use_container_width=True,
        height=350
    )

    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Filtered Employee Data",
        data=csv,
        file_name="hr_employee_analytics.csv",
        mime="text/csv"
    )

# ============================================================
# FOOTER
# ============================================================

st.html("""
<div class="footer">
    HR INTELLIGENCE SYSTEM &nbsp; | &nbsp; EMPLOYEE ANALYTICS
</div>
""")
