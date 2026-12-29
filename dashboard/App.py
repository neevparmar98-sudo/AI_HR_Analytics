
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
import html

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="HR Intelligence Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# DATA LOADING
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "processed" / "employee_attrition_cleaned.csv"


@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)
    data.columns = data.columns.str.lower().str.strip()

    numeric_columns = [
        "age", "monthlyincome", "totalworkingyears",
        "yearsatcompany", "jobsatisfaction",
        "worklifebalance", "jobinvolvement",
        "performancerating", "yearsincurrentrole",
        "yearswithcurrmanager"
    ]

    for column in numeric_columns:
        if column in data.columns:
            data[column] = pd.to_numeric(data[column], errors="coerce")

    return data


try:
    df = load_data()
except FileNotFoundError:
    st.error(f"Dataset not found: {DATA_PATH}")
    st.stop()
except Exception as error:
    st.error(f"Error loading dataset: {error}")
    st.stop()


required_columns = [
    "attrition", "department", "overtime",
    "gender", "jobrole", "monthlyincome",
    "jobsatisfaction", "age"
]

missing_columns = [col for col in required_columns if col not in df.columns]

if missing_columns:
    st.error(f"Missing columns: {missing_columns}")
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
    --text: #ffffff;
    --border: rgba(105, 170, 255, 0.17);
}

/* MAIN APPLICATION */

.stApp {
    background:
        radial-gradient(ellipse at 12% 0%, rgba(25,91,160,.20), transparent 32%),
        radial-gradient(ellipse at 90% 35%, rgba(16,85,140,.10), transparent 35%),
        linear-gradient(145deg,#050a14 0%,#091426 48%,#050b17 100%);
    color: #FFFFFF;
    font-family: 'Inter', sans-serif;
}

.block-container {
    max-width: 1600px !important;
    padding-top: 4.5rem !important;
    padding-bottom: 3rem !important;
}

header[data-testid="stHeader"] {
    background: rgba(5,11,22,.88) !important;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#0d1b30 0%,#081321 100%) !important;
    border-right: 1px solid rgba(75,160,255,.20);
}

[data-testid="stSidebar"] > div {
    padding-top: 1.5rem !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] small {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
    font-weight: 900 !important;
}

/* SIDEBAR PAGE NAVIGATION */

[data-testid="stSidebarNav"] a,
[data-testid="stSidebarNav"] a span,
[data-testid="stSidebarNav"] a p {
    color: #FFFFFF !important;
    font-weight: 800 !important;
}

[data-testid="stSidebarNav"] a[aria-current="page"] {
    background: rgba(66,165,255,.13) !important;
    color: #FFFFFF !important;
}

[data-testid="stSidebarNav"] a:hover,
[data-testid="stSidebarNav"] a:hover span {
    color: #55D6FF !important;
}

/* ============================================================
   SIDEBAR FILTERS - MULTISELECT FIX
   ============================================================ */

/* Main multiselect input container */

[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: #142741 !important;
    background-color: #142741 !important;
    border: 1px solid #29496d !important;
    border-radius: 9px !important;
    box-shadow: none !important;
}

/* Multiselect input text */

[data-testid="stSidebar"] [data-baseweb="select"] input {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* Selected filter chips - Department, Overtime, Gender */

[data-testid="stSidebar"] div[data-baseweb="tag"] {
    background: #1765A9 !important;
    background-color: #1765A9 !important;
    border: 1px solid #42A5FF !important;
    border-radius: 7px !important;
    box-shadow: none !important;
}

/* Selected chip text */

[data-testid="stSidebar"] div[data-baseweb="tag"] *,
[data-testid="stSidebar"] div[data-baseweb="tag"] span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    font-weight: 800 !important;
}

/* Selected chip close icon */

[data-testid="stSidebar"] div[data-baseweb="tag"] svg {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
}

/* Dropdown popup */

[data-baseweb="popover"] {
    background: #10233B !important;
    background-color: #10233B !important;
    border: 1px solid #31577F !important;
    border-radius: 9px !important;
}

/* Dropdown menu */

[data-baseweb="menu"] {
    background: #10233B !important;
    background-color: #10233B !important;
}

/* Every dropdown option */

[data-baseweb="menu"] li,
[data-baseweb="menu"] [role="option"] {
    background: #10233B !important;
    background-color: #10233B !important;
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

/* Dropdown option text */

[data-baseweb="menu"] li *,
[data-baseweb="menu"] [role="option"] * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* Dropdown hover */

[data-baseweb="menu"] li:hover,
[data-baseweb="menu"] [role="option"]:hover {
    background: #1B4169 !important;
    background-color: #1B4169 !important;
}

/* Focused dropdown option */

[data-baseweb="menu"] [aria-selected="true"] {
    background: #1765A9 !important;
    background-color: #1765A9 !important;
    color: #FFFFFF !important;
}

/* Remove red focus styling from filter controls */

[data-testid="stSidebar"] [data-baseweb="select"]:focus-within > div {
    border-color: #42A5FF !important;
    box-shadow: 0 0 0 1px #42A5FF !important;
}

/* Dropdown arrow */

[data-testid="stSidebar"] [data-baseweb="select"] svg {
    color: #FFFFFF !important;
    stroke: #FFFFFF !important;
}

/* SIDEBAR BUTTON */

[data-testid="stSidebar"] .stButton button {
    background: #142943 !important;
    color: #FFFFFF !important;
    border: 1px solid #31577f !important;
    border-radius: 9px !important;
    font-weight: 800 !important;
}

[data-testid="stSidebar"] .stButton button p {
    color: #FFFFFF !important;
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
        radial-gradient(circle at 85% 15%,rgba(58,155,255,.23),transparent 30%),
        linear-gradient(115deg,#10223c 0%,#15395e 55%,#0b1b31 100%);
    border: 1px solid rgba(105,180,255,.28);
    box-shadow: 0 18px 55px rgba(0,0,0,.30);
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
    border: 1px solid rgba(115,193,255,.18);
    box-shadow:
        0 0 0 28px rgba(115,193,255,.025),
        0 0 0 58px rgba(115,193,255,.018);
}

.hero-label {
    color: #FFFFFF !important;
    font-size: 10px;
    font-weight: 900;
    letter-spacing: 4px;
    margin-bottom: 17px;
}

.hero-title {
    color: #FFFFFF !important;
    font-size: 39px;
    font-weight: 900;
    letter-spacing: -1.3px;
    margin-bottom: 12px;
}

/* SECTION HEADINGS */

.section-title {
    display: flex;
    align-items: center;
    gap: 12px;
    color: #FFFFFF !important;
    font-size: 19px;
    font-weight: 900 !important;
    letter-spacing: .4px;
    margin-top: 29px;
    margin-bottom: 7px;
}

.section-subtitle {
    color: #FFFFFF !important;
    font-size: 12px;
    font-weight: 600;
    line-height: 1.7;
    margin-bottom: 19px;
}

/* KPI CARDS */

div[data-testid="stMetric"] {
    position: relative;
    overflow: hidden;
    background: linear-gradient(145deg,rgba(20,43,72,.97),rgba(10,25,44,.97)) !important;
    border: 1px solid rgba(80,160,255,.23);
    border-radius: 17px;
    padding: 23px 21px;
    min-height: 126px;
    box-shadow: 0 10px 28px rgba(0,0,0,.20);
    transition: .25s ease;
}

div[data-testid="stMetric"]:hover {
    border-color: rgba(83,178,255,.58);
    transform: translateY(-3px);
}

div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] p,
div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] * {
    color: #FFFFFF !important;
}

div[data-testid="stMetricLabel"] p {
    font-size: 11px !important;
    font-weight: 800 !important;
}

div[data-testid="stMetricValue"] * {
    font-size: 28px !important;
    font-weight: 900 !important;
}

/* CHART CONTAINERS */

div[data-testid="stPlotlyChart"] {
    background: linear-gradient(145deg,rgba(17,34,56,.88),rgba(9,22,39,.92));
    border: 1px solid rgba(88,163,235,.17);
    border-radius: 17px;
    padding: 12px 10px 7px;
    box-shadow: 0 9px 27px rgba(0,0,0,.16);
}

/* BUTTONS */

.stButton button,
.stDownloadButton button {
    background: linear-gradient(120deg,#1479d0,#14539b) !important;
    color: #FFFFFF !important;
    border: 1px solid #398fdc !important;
    border-radius: 9px !important;
    font-weight: 800 !important;
    min-height: 40px;
}

.stButton button p,
.stDownloadButton button p {
    color: #FFFFFF !important;
    font-weight: 800 !important;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: linear-gradient(120deg,#238ee8,#1768b5) !important;
    border-color: #7bc7ff !important;
}

/* MAIN INPUTS */

[data-baseweb="select"] > div {
    background: #142741 !important;
    border-color: #29496d !important;
    color: #FFFFFF !important;
}

[data-baseweb="select"] input,
[data-baseweb="select"] span {
    color: #FFFFFF !important;
}

/* EXPANDER */

[data-testid="stExpander"] {
    background: linear-gradient(145deg,#10233b,#0b192c) !important;
    border: 1px solid rgba(88,163,235,.24) !important;
    border-radius: 14px !important;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary span {
    color: #FFFFFF !important;
    font-weight: 800 !important;
}

/* DATAFRAME */

[data-testid="stDataFrame"] {
    border: 1px solid rgba(88,163,235,.20);
    border-radius: 12px;
}

/* ALERTS */

[data-testid="stAlert"] {
    background: #132944 !important;
    color: #FFFFFF !important;
    border: 1px solid rgba(88,170,255,.25);
    border-radius: 12px;
}

[data-testid="stAlert"] p {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

/* GENERAL TEXT */

.stApp p,
.stApp label,
.stApp small,
.stApp li {
    color: #FFFFFF;
}

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #FFFFFF !important;
    font-weight: 900 !important;
}

/* PLOTLY TEXT */

.js-plotly-plot .plotly text {
    fill: #FFFFFF !important;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #FFFFFF !important;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: .5px;
    line-height: 2;
    padding: 29px 10px;
    border-top: 1px solid rgba(88,163,235,.17);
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

    div[data-testid="stMetricValue"] * {
        font-size: 22px !important;
    }
}
</style>
""")


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def section_heading(title, subtitle):
    st.html(f"""
    <div class="section-title">{html.escape(title)}</div>
    <div class="section-subtitle">{html.escape(subtitle)}</div>
    """)


def get_attrition_summary(data):
    total = len(data)

    if total == 0:
        return 0, 0, 0, 0.0

    left = (
        data["attrition"].astype(str).str.strip().str.lower() == "yes"
    ).sum()

    stayed = total - left
    rate = left / total * 100

    return total, int(left), int(stayed), rate


def style_chart(fig, height=350):
    fig.update_layout(
        template="plotly_dark",
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter", color="#FFFFFF", size=11),
        title=dict(font=dict(size=15, color="#FFFFFF"), x=.03, xanchor="left"),
        margin=dict(l=20, r=20, t=60, b=30),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#FFFFFF")
        ),
        hoverlabel=dict(
            bgcolor="#142b48",
            bordercolor="#42a5ff",
            font=dict(color="#FFFFFF", family="Inter")
        )
    )

    fig.update_xaxes(
        gridcolor="rgba(150,180,220,.09)",
        zerolinecolor="rgba(150,180,220,.10)",
        tickfont=dict(color="#FFFFFF"),
        title_font=dict(color="#FFFFFF")
    )

    fig.update_yaxes(
        gridcolor="rgba(150,180,220,.09)",
        zerolinecolor="rgba(150,180,220,.10)",
        tickfont=dict(color="#FFFFFF"),
        title_font=dict(color="#FFFFFF")
    )

    return fig


# ============================================================
# SIDEBAR FILTERS
# ============================================================

departments = sorted(df["department"].dropna().unique().tolist())
overtime_values = sorted(df["overtime"].dropna().unique().tolist())
gender_values = sorted(df["gender"].dropna().unique().tolist())


def reset_filters():
    st.session_state["department_filter"] = departments
    st.session_state["overtime_filter"] = overtime_values
    st.session_state["gender_filter"] = gender_values


if "department_filter" not in st.session_state:
    st.session_state["department_filter"] = departments

if "overtime_filter" not in st.session_state:
    st.session_state["overtime_filter"] = overtime_values

if "gender_filter" not in st.session_state:
    st.session_state["gender_filter"] = gender_values


st.sidebar.markdown("## ⚙️ DASHBOARD CONTROLS")
st.sidebar.caption("Filter your workforce data")

st.sidebar.multiselect(
    "Department",
    options=departments,
    key="department_filter"
)

st.sidebar.multiselect(
    "Overtime",
    options=overtime_values,
    key="overtime_filter"
)

st.sidebar.multiselect(
    "Gender",
    options=gender_values,
    key="gender_filter"
)

st.sidebar.button(
    "↻ Reset All Filters",
    on_click=reset_filters,
    use_container_width=True
)

st.sidebar.divider()
st.sidebar.caption("HR INTELLIGENCE SYSTEM")
st.sidebar.caption("Employee Analytics | Attrition Insights")


# ============================================================
# APPLY FILTERS
# ============================================================

filtered_df = df[
    df["department"].isin(st.session_state["department_filter"])
    & df["overtime"].isin(st.session_state["overtime_filter"])
    & df["gender"].isin(st.session_state["gender_filter"])
].copy()


# ============================================================
# HERO
# ============================================================

st.html("""
<div class="hero">
    <div class="hero-label">
        PEOPLE ANALYTICS &nbsp; / &nbsp; INTELLIGENCE SYSTEM
    </div>
    <div class="hero-title">
        HR Intelligence Dashboard
    </div>
    <div class="hero-subtitle">
        A unified view of workforce performance, employee behaviour,
        compensation and attrition patterns.
    </div>

    <div class="hero-status">
        ANALYTICS PLATFORM | LIVE FILTERED VIEW
    </div>
</div>
""")


# ============================================================
# EMPTY FILTER CHECK
# ============================================================

if filtered_df.empty:
    st.warning("No employees match your selected filters.")
    st.info("Please select at least one option in each filter.")
    st.stop()


# ============================================================
# WORKFORCE OVERVIEW
# ============================================================

total, left, stayed, attrition_rate = get_attrition_summary(filtered_df)

section_heading(
    "WORKFORCE OVERVIEW",
    "Key workforce performance indicators"
)

kpi_columns = st.columns(4)

kpi_items = [
    ("TOTAL EMPLOYEES", f"{total:,}"),
    ("EMPLOYEES LEFT", f"{left:,}"),
    ("EMPLOYEES STAYED", f"{stayed:,}"),
    ("ATTRITION RATE", f"{attrition_rate:.2f}%")
]

for column, (label, value) in zip(kpi_columns, kpi_items):
    with column:
        st.metric(label=label, value=value)


# ============================================================
# WORKFORCE SNAPSHOT
# ============================================================

section_heading(
    "WORKFORCE SNAPSHOT",
    "Additional indicators for the selected employee population"
)

snapshot_columns = st.columns(3)

with snapshot_columns[0]:
    average_age = filtered_df["age"].mean()
    st.metric(
        "AVERAGE EMPLOYEE AGE",
        f"{average_age:.1f} years" if pd.notna(average_age) else "N/A"
    )

with snapshot_columns[1]:
    average_income = filtered_df["monthlyincome"].mean()
    st.metric(
        "AVERAGE MONTHLY INCOME",
        f"{average_income:,.0f}" if pd.notna(average_income) else "N/A"
    )

with snapshot_columns[2]:
    st.metric(
        "DEPARTMENTS REPRESENTED",
        f"{filtered_df['department'].nunique()}"
    )


# ============================================================
# DEPARTMENT ANALYTICS
# ============================================================

section_heading(
    "DEPARTMENT ANALYTICS",
    "Understand attrition patterns across business departments"
)

department_data = (
    filtered_df.groupby("department")
    .agg(
        total_employees=("attrition", "count"),
        employees_left=(
            "attrition",
            lambda x: (x.astype(str).str.strip().str.lower() == "yes").sum()
        )
    )
    .reset_index()
)

department_data["attrition_rate"] = (
    department_data["employees_left"]
    / department_data["total_employees"] * 100
)

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        department_data,
        x="department",
        y="attrition_rate",
        color="attrition_rate",
        text=department_data["attrition_rate"].map(lambda x: f"{x:.1f}%"),
        title="Attrition Rate by Department",
        color_continuous_scale="Blues",
        labels={
            "department": "Department",
            "attrition_rate": "Attrition Rate (%)"
        }
    )
    fig.update_traces(textposition="outside")
    fig.update_coloraxes(showscale=False)
    st.plotly_chart(style_chart(fig), use_container_width=True)

with col2:
    fig = px.pie(
        department_data,
        names="department",
        values="total_employees",
        hole=.62,
        title="Workforce Distribution by Department"
    )
    fig.update_traces(textposition="inside", textinfo="percent+label")
    st.plotly_chart(style_chart(fig), use_container_width=True)


# ============================================================
# OVERTIME ANALYTICS
# ============================================================

section_heading(
    "WORK PATTERN ANALYSIS",
    "Explore the relationship between overtime and employee attrition"
)

overtime_data = (
    filtered_df.groupby("overtime")
    .agg(
        total_employees=("attrition", "count"),
        employees_left=(
            "attrition",
            lambda x: (x.astype(str).str.strip().str.lower() == "yes").sum()
        )
    )
    .reset_index()
)

overtime_data["attrition_rate"] = (
    overtime_data["employees_left"]
    / overtime_data["total_employees"] * 100
)

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        overtime_data,
        x="overtime",
        y="attrition_rate",
        color="overtime",
        text=overtime_data["attrition_rate"].map(lambda x: f"{x:.2f}%"),
        title="Attrition Rate by Overtime",
        color_discrete_sequence=["#38bdf8", "#f59e0b"],
        labels={
            "overtime": "Overtime",
            "attrition_rate": "Attrition Rate (%)"
        }
    )
    fig.update_traces(textposition="outside")
    st.plotly_chart(style_chart(fig), use_container_width=True)

with col2:
    fig = px.bar(
        overtime_data,
        x="overtime",
        y="total_employees",
        color="overtime",
        text="total_employees",
        title="Employees by Overtime Status",
        color_discrete_sequence=["#38bdf8", "#f59e0b"],
        labels={
            "overtime": "Overtime",
            "total_employees": "Employees"
        }
    )
    fig.update_traces(textposition="outside")
    st.plotly_chart(style_chart(fig), use_container_width=True)


# ============================================================
# JOB ROLE ANALYTICS
# ============================================================

section_heading(
    "JOB ROLE ANALYSIS",
    "Identify job roles with higher observed employee attrition"
)

jobrole_data = (
    filtered_df.groupby("jobrole")
    .agg(
        total_employees=("attrition", "count"),
        employees_left=(
            "attrition",
            lambda x: (x.astype(str).str.strip().str.lower() == "yes").sum()
        )
    )
    .reset_index()
)

jobrole_data["attrition_rate"] = (
    jobrole_data["employees_left"]
    / jobrole_data["total_employees"] * 100
)

jobrole_data = jobrole_data.sort_values("attrition_rate", ascending=True)

fig = px.bar(
    jobrole_data,
    x="attrition_rate",
    y="jobrole",
    orientation="h",
    color="attrition_rate",
    text=jobrole_data["attrition_rate"].map(lambda x: f"{x:.1f}%"),
    title="Attrition Rate by Job Role",
    color_continuous_scale="Blues",
    labels={
        "jobrole": "Job Role",
        "attrition_rate": "Attrition Rate (%)"
    }
)

fig.update_traces(textposition="outside")
fig.update_coloraxes(showscale=False)
st.plotly_chart(style_chart(fig, height=480), use_container_width=True)


# ============================================================
# EMPLOYEE SATISFACTION
# ============================================================

section_heading(
    "EMPLOYEE SATISFACTION",
    "Explore job satisfaction levels and employee attrition"
)

satisfaction_data = (
    filtered_df.groupby("jobsatisfaction")
    .agg(
        total_employees=("attrition", "count"),
        employees_left=(
            "attrition",
            lambda x: (x.astype(str).str.strip().str.lower() == "yes").sum()
        )
    )
    .reset_index()
)

satisfaction_data["attrition_rate"] = (
    satisfaction_data["employees_left"]
    / satisfaction_data["total_employees"] * 100
)

fig = px.line(
    satisfaction_data,
    x="jobsatisfaction",
    y="attrition_rate",
    markers=True,
    text=satisfaction_data["attrition_rate"].map(lambda x: f"{x:.1f}%"),
    title="Attrition Rate by Job Satisfaction Level",
    labels={
        "jobsatisfaction": "Job Satisfaction Level",
        "attrition_rate": "Attrition Rate (%)"
    }
)

fig.update_traces(
    line=dict(width=3, color="#38bdf8"),
    marker=dict(size=10),
    textposition="top center"
)

st.plotly_chart(style_chart(fig), use_container_width=True)


# ============================================================
# COMPENSATION ANALYTICS
# ============================================================

section_heading(
    "COMPENSATION ANALYSIS",
    "Compare average monthly income between employees who stayed and left"
)

salary_data = (
    filtered_df.groupby("attrition")["monthlyincome"]
    .mean()
    .reset_index()
)

salary_data["attrition"] = salary_data["attrition"].astype(str)

fig = px.bar(
    salary_data,
    x="attrition",
    y="monthlyincome",
    color="attrition",
    text=salary_data["monthlyincome"].map(lambda x: f"{x:,.0f}"),
    title="Average Monthly Income by Attrition Status",
    color_discrete_sequence=["#38bdf8", "#f59e0b"],
    labels={
        "attrition": "Attrition Status",
        "monthlyincome": "Average Monthly Income"
    }
)

fig.update_traces(textposition="outside")
st.plotly_chart(style_chart(fig), use_container_width=True)


# ============================================================
# AGE ANALYTICS
# ============================================================

section_heading(
    "AGE DISTRIBUTION",
    "Understand the age profile of the selected workforce"
)

age_data = filtered_df.copy()

age_data["age_group"] = pd.cut(
    age_data["age"],
    bins=[17, 25, 35, 45, 55, 65, 100],
    labels=["18–25", "26–35", "36–45", "46–55", "56–65", "66+"]
)

age_summary = (
    age_data.groupby("age_group", observed=False)
    .size()
    .reset_index(name="employees")
)

fig = px.bar(
    age_summary,
    x="age_group",
    y="employees",
    text="employees",
    title="Employee Distribution by Age Group",
    color="employees",
    color_continuous_scale="Blues",
    labels={
        "age_group": "Age Group",
        "employees": "Employees"
    }
)

fig.update_traces(textposition="outside")
fig.update_coloraxes(showscale=False)
st.plotly_chart(style_chart(fig), use_container_width=True)


# ============================================================
# EMPLOYEE DATA EXPLORER
# ============================================================

section_heading(
    "EMPLOYEE DATA EXPLORER",
    "Explore employee records matching your selected filters"
)

with st.expander("View filtered employee records"):

    st.write(f"Showing {len(filtered_df):,} employee records.")

    st.dataframe(
        filtered_df,
        use_container_width=True,
        height=400
    )

    csv_data = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Filtered Employee Data",
        data=csv_data,
        file_name="hr_filtered_employee_data.csv",
        mime="text/csv"
    )


# ============================================================
# FOOTER
# ============================================================

st.html("""
<div class="footer">
    HR INTELLIGENCE DASHBOARD |
    PEOPLE ANALYTICS & EMPLOYEE ATTRITION INSIGHTS
</div>
""")
