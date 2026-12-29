
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
import html

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Attrition Prediction | HR Intelligence",
    page_icon="🎯",
    layout="wide"
)

# ============================================================
# PROJECT PATHS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

MODEL_PATH = PROJECT_ROOT / "models" / "hr_attrition_model.joblib"

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "employee_attrition_cleaned.csv"
)

# ============================================================
# LOAD MODEL AND DATA
# ============================================================

@st.cache_resource
def load_model():

    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

    saved_model = joblib.load(MODEL_PATH)

    return saved_model["model"], saved_model["threshold"]


@st.cache_data
def load_data():

    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    data = pd.read_csv(DATA_PATH)
    data.columns = data.columns.str.lower().str.strip()

    return data


try:
    model, threshold = load_model()
    df = load_data()

except Exception as error:
    st.error(f"Unable to load project files: {error}")
    st.stop()


# ============================================================
# FEATURE PREPARATION
# ============================================================

required_columns = ["attrition", "employeenumber"]

if not all(column in df.columns for column in required_columns):
    st.error("The dataset is missing required columns.")
    st.stop()

feature_data = df.drop(
    columns=["attrition", "employeenumber"]
)

feature_columns = feature_data.columns.tolist()

numerical_features = feature_data.select_dtypes(
    include=["int64", "float64"]
).columns.tolist()

categorical_features = feature_data.select_dtypes(
    include=["object"]
).columns.tolist()


# ============================================================
# ONE-CLICK TEST PROFILES
# ============================================================

HIGH_RISK_PROFILE = {
    "age": 26,
    "businesstravel": "Travel_Frequently",
    "dailyrate": 500,
    "department": "Sales",
    "distancefromhome": 15,
    "education": 2,
    "educationfield": "Marketing",
    "environmentsatisfaction": 1,
    "gender": "Male",
    "hourlyrate": 45,
    "jobinvolvement": 2,
    "joblevel": 1,
    "jobrole": "Sales Representative",
    "jobsatisfaction": 1,
    "maritalstatus": "Single",
    "monthlyincome": 2500,
    "monthlyrate": 10000,
    "numcompaniesworked": 4,
    "overtime": "Yes",
    "percentsalaryhike": 12,
    "performancerating": 3,
    "relationshipsatisfaction": 1,
    "stockoptionlevel": 0,
    "totalworkingyears": 3,
    "trainingtimeslastyear": 2,
    "worklifebalance": 1,
    "yearsatcompany": 1,
    "yearsincurrentrole": 0,
    "yearssincelastpromotion": 0,
    "yearswithcurrmanager": 0
}

LOW_RISK_PROFILE = {
    "age": 45,
    "businesstravel": "Travel_Rarely",
    "dailyrate": 500,
    "department": "Research & Development",
    "distancefromhome": 5,
    "education": 3,
    "educationfield": "Life Sciences",
    "environmentsatisfaction": 4,
    "gender": "Male",
    "hourlyrate": 65,
    "jobinvolvement": 4,
    "joblevel": 3,
    "jobrole": "Research Scientist",
    "jobsatisfaction": 4,
    "maritalstatus": "Married",
    "monthlyincome": 8000,
    "monthlyrate": 15000,
    "numcompaniesworked": 2,
    "overtime": "No",
    "percentsalaryhike": 15,
    "performancerating": 3,
    "relationshipsatisfaction": 4,
    "stockoptionlevel": 1,
    "totalworkingyears": 15,
    "trainingtimeslastyear": 3,
    "worklifebalance": 4,
    "yearsatcompany": 10,
    "yearsincurrentrole": 7,
    "yearssincelastpromotion": 3,
    "yearswithcurrmanager": 7
}


def load_test_profile(profile):
    """
    Populate all Streamlit widget values before the next rerun.
    Called by the quick-profile buttons.
    """

    for column in feature_columns:

        if column not in profile:
            continue

        widget_key = (
            f"numeric_{column}"
            if column in numerical_features
            else f"category_{column}"
        )

        value = profile[column]

        if column in numerical_features:

            values = feature_data[column].dropna()

            minimum = values.min()
            maximum = values.max()

            # Keep the preset within the dataset's valid range.
            value = max(minimum, min(maximum, value))

            if pd.api.types.is_integer_dtype(feature_data[column]):
                value = int(round(value))
            else:
                value = float(value)

        else:

            options = feature_data[column].dropna().unique().tolist()

            # Fall back to the dataset's most frequent category
            # if a preset category is unavailable.
            if value not in options:
                value = feature_data[column].mode().iloc[0]

        st.session_state[widget_key] = value

    st.session_state["active_test_profile"] = (
        "HIGH-RISK TEST PROFILE"
        if profile is HIGH_RISK_PROFILE
        else "LOW-RISK TEST PROFILE"
    )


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
    --muted: #ffffff;
    --border: rgba(105, 170, 255, 0.17);
}

/* MAIN APPLICATION */

.stApp {
    background:
        radial-gradient(ellipse at 12% 0%, rgba(25, 91, 160, 0.20), transparent 32%),
        radial-gradient(ellipse at 90% 35%, rgba(16, 85, 140, 0.10), transparent 35%),
        linear-gradient(145deg, #050a14 0%, #091426 48%, #050b17 100%);
    color: #FFFFFF;
    font-family: 'Inter', sans-serif;
}

.block-container {
    max-width: 1600px !important;
    padding-top: 4.5rem !important;
    padding-bottom: 3rem !important;
}

/* TOP HEADER */

header[data-testid="stHeader"] {
    background: rgba(5, 11, 22, 0.88) !important;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background:
        linear-gradient(180deg, #0d1b30 0%, #081321 100%) !important;
    border-right: 1px solid rgba(75, 160, 255, 0.20);
}

[data-testid="stSidebar"] > div {
    padding-top: 1.5rem !important;
}

/* SIDEBAR TEXT */

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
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

/* SIDEBAR INPUTS */

[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: #142741 !important;
    border: 1px solid #29496d !important;
    border-radius: 9px !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] input {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-baseweb="tag"] {
    background: #1765a9 !important;
}

[data-testid="stSidebar"] [data-baseweb="tag"] span {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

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

.hero-subtitle {
    color: #FFFFFF !important;
    font-size: 13px;
    font-weight: 600;
    line-height: 1.9;
    max-width: 760px;
}

/* SECTION HEADINGS */

.section-title {
    display: flex;
    align-items: center;
    gap: 12px;
    color: #FFFFFF !important;
    font-size: 19px;
    font-weight: 900 !important;
    letter-spacing: 0.4px;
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

div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] p {
    color: #FFFFFF !important;
    font-size: 11px !important;
    font-weight: 800 !important;
    letter-spacing: 0.7px;
}

div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] * {
    color: #FFFFFF !important;
    font-size: 28px !important;
    font-weight: 900 !important;
    letter-spacing: -0.6px;
}

div[data-testid="stMetricDelta"] {
    color: #FFFFFF !important;
}

/* GENERAL BUTTONS */

.stButton button,
.stDownloadButton button {
    background: linear-gradient(120deg, #1479d0, #14539b) !important;
    color: #FFFFFF !important;
    border: 1px solid #398fdc !important;
    border-radius: 9px !important;
    font-weight: 800 !important;
    min-height: 40px;
    transition: 0.2s ease;
}

.stButton button p,
.stDownloadButton button p {
    color: #FFFFFF !important;
    font-weight: 800 !important;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: linear-gradient(120deg, #238ee8, #1768b5) !important;
    border-color: #7bc7ff !important;
    box-shadow: 0 5px 17px rgba(32, 139, 230, 0.22);
}

/* FORM INPUTS */

[data-baseweb="select"] > div,
[data-baseweb="input"] > div {
    background: #142741 !important;
    border: 1px solid #29496d !important;
    color: #FFFFFF !important;
    border-radius: 9px !important;
}

[data-baseweb="select"] *,
[data-baseweb="input"] input {
    color: #FFFFFF !important;
}

[data-testid="stNumberInput"] button {
    background: #142741 !important;
    color: #FFFFFF !important;
    border-color: #29496d !important;
}

/* FORM CONTAINER */

[data-testid="stForm"] {
    background: linear-gradient(145deg, #10233b, #0b192c);
    border: 1px solid rgba(88, 163, 235, 0.24);
    border-radius: 17px;
    padding: 22px;
}

/* FORM SUBMIT BUTTON — ALWAYS BLUE */

[data-testid="stFormSubmitButton"] button,
[data-testid="stForm"] button {
    background: linear-gradient(120deg, #1479d0, #14539b) !important;
    background-color: #1479d0 !important;
    color: #FFFFFF !important;
    border: 1px solid #42a5ff !important;
    border-radius: 9px !important;
    font-weight: 800 !important;
    min-height: 45px !important;
    box-shadow: 0 5px 18px rgba(20, 121, 208, 0.30) !important;
}

[data-testid="stFormSubmitButton"] button *,
[data-testid="stForm"] button * {
    color: #FFFFFF !important;
    font-weight: 800 !important;
}

[data-testid="stFormSubmitButton"] button:hover,
[data-testid="stForm"] button:hover {
    background: linear-gradient(120deg, #238ee8, #1768b5) !important;
    background-color: #238ee8 !important;
    border: 1px solid #55d6ff !important;
    color: #FFFFFF !important;
}

/* EXPANDER */

[data-testid="stExpander"] {
    background: linear-gradient(145deg, #10233b, #0b192c) !important;
    border: 1px solid rgba(88, 163, 235, 0.24) !important;
    border-radius: 14px !important;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary span {
    color: #FFFFFF !important;
    font-weight: 800 !important;
}

/* DATAFRAME */

[data-testid="stDataFrame"] {
    border: 1px solid rgba(88, 163, 235, 0.20);
    border-radius: 12px;
}

/* ALERTS */

[data-testid="stAlert"] {
    background: #132944 !important;
    color: #FFFFFF !important;
    border: 1px solid rgba(88, 170, 255, 0.25);
    border-radius: 12px;
}

[data-testid="stAlert"] p {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

/* PROGRESS BAR */

[data-testid="stProgressBar"] > div {
    background: #142741 !important;
    border-radius: 20px;
}

[data-testid="stProgressBar"] > div > div {
    background: linear-gradient(90deg, #1479d0, #55d6ff) !important;
    border-radius: 20px;
}

/* DIVIDERS */

hr {
    border-color: rgba(105, 170, 255, 0.17) !important;
}

/* HIGH CONTRAST TEXT */

.stApp,
.stApp p,
.stApp label,
.stApp small,
.stApp li {
    color: #FFFFFF !important;
}

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #FFFFFF !important;
    font-weight: 900 !important;
}

/* HERO TEXT */

.hero-label,
.hero-title,
.hero-subtitle {
    color: #FFFFFF !important;
}

/* SIDEBAR TEXT */

[data-testid="stSidebar"] *,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span {
    color: #FFFFFF !important;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #FFFFFF !important;
    font-size: 10px;
    font-weight: 700;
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

    [data-testid="stForm"] {
        padding: 14px;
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


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.markdown("## 🎯 PREDICTION CONTROLS")

st.sidebar.caption(
    "Employee Attrition Risk Assessment"
)

st.sidebar.divider()

st.sidebar.markdown("### MODEL INFORMATION")

st.sidebar.metric(
    "Decision Threshold",
    f"{threshold * 100:.0f}%"
)

st.sidebar.metric(
    "Total Model Features",
    f"{len(feature_columns)}"
)

st.sidebar.metric(
    "Numerical Features",
    f"{len(numerical_features)}"
)

st.sidebar.metric(
    "Categorical Features",
    f"{len(categorical_features)}"
)

st.sidebar.divider()

st.sidebar.caption("HR INTELLIGENCE SYSTEM")
st.sidebar.caption("Attrition Prediction")


# ============================================================
# HERO SECTION
# ============================================================

st.html("""
<div class="hero">

    <div class="hero-label">
        PEOPLE ANALYTICS &nbsp; / &nbsp; MACHINE LEARNING
    </div>

    <div class="hero-title">
        Employee Attrition Prediction
    </div>

    <div class="hero-subtitle">
        Estimate employee attrition probability using a trained
        Machine Learning model. Explore workforce characteristics
        through an interactive prediction interface.
    </div>

</div>
""")


# ============================================================
# MODEL OVERVIEW
# ============================================================

section_heading(
    "MODEL OVERVIEW",
    "Machine learning configuration used for employee attrition estimation."
)

k1, k2, k3, k4 = st.columns(4)

k1.metric("PREDICTION MODEL", "Logistic Regression")
k2.metric("DECISION THRESHOLD", f"{threshold * 100:.0f}%")
k3.metric("TOTAL FEATURES", f"{len(feature_columns)}")
k4.metric("TRAINING DATASET", f"{len(df):,} Employees")


# ============================================================
# EMPLOYEE INPUT FORM
# ============================================================

section_heading(
    "01 / EMPLOYEE INFORMATION",
    "Enter employee details or use a one-click test profile."
)

# ============================================================
# QUICK TEST PROFILE BUTTONS
# ============================================================

st.markdown("### QUICK TEST PROFILES")

test_col1, test_col2 = st.columns(2)

with test_col1:

    st.button(
        "⚠️ LOAD HIGH-RISK TEST PROFILE",
        key="high_risk_profile",
        use_container_width=True,
        on_click=load_test_profile,
        args=(HIGH_RISK_PROFILE,)
    )

with test_col2:

    st.button(
        "🛡️ LOAD LOW-RISK TEST PROFILE",
        key="low_risk_profile",
        use_container_width=True,
        on_click=load_test_profile,
        args=(LOW_RISK_PROFILE,)
    )

active_profile = st.session_state.get("active_test_profile")

if active_profile:
    st.success(f"{active_profile} LOADED SUCCESSFULLY. Review the fields below and generate your prediction.")

st.info(
    "All input fields are generated from the original dataset. "
    "The model receives the same 30 predictor columns used during training."
)

# ============================================================
# INITIALIZE DEFAULT VALUES
# ============================================================

for column in numerical_features:

    widget_key = f"numeric_{column}"

    if widget_key not in st.session_state:

        values = feature_data[column].dropna()

        default = float(values.median())

        if pd.api.types.is_integer_dtype(feature_data[column]):
            st.session_state[widget_key] = int(round(default))
        else:
            st.session_state[widget_key] = default


for column in categorical_features:

    widget_key = f"category_{column}"

    if widget_key not in st.session_state:
        st.session_state[widget_key] = feature_data[column].mode().iloc[0]


# ============================================================
# EMPLOYEE INPUT FORM
# ============================================================

input_values = {}

with st.form("attrition_prediction_form"):

    st.markdown("### EMPLOYEE PROFILE")

    numeric_col1, numeric_col2 = st.columns(2)

    for index, column in enumerate(numerical_features):

        target_col = (
            numeric_col1 if index % 2 == 0 else numeric_col2
        )

        with target_col:

            values = feature_data[column].dropna()

            minimum = float(values.min())
            maximum = float(values.max())

            widget_key = f"numeric_{column}"

            if pd.api.types.is_integer_dtype(feature_data[column]):

                input_values[column] = st.number_input(
                    column.replace("_", " ").title(),
                    min_value=int(minimum),
                    max_value=int(maximum),
                    step=1,
                    key=widget_key
                )

            else:

                input_values[column] = st.number_input(
                    column.replace("_", " ").title(),
                    min_value=minimum,
                    max_value=maximum,
                    step=0.1,
                    key=widget_key
                )

    st.divider()

    st.markdown("### EMPLOYEE WORK PROFILE")

    category_col1, category_col2 = st.columns(2)

    for index, column in enumerate(categorical_features):

        target_col = (
            category_col1 if index % 2 == 0 else category_col2
        )

        with target_col:

            options = sorted(
                feature_data[column].dropna().unique().tolist()
            )

            widget_key = f"category_{column}"

            input_values[column] = st.selectbox(
                column.replace("_", " ").title(),
                options=options,
                key=widget_key
            )

    st.divider()

    submitted = st.form_submit_button(
        "GENERATE ATTRITION PREDICTION",
        use_container_width=True
    )


# ============================================================
# PREDICTION ENGINE
# ============================================================

if submitted:

    try:

        employee = pd.DataFrame(
            [input_values],
            columns=feature_columns
        )

        probability = model.predict_proba(employee)[0][1]

        prediction = int(probability >= threshold)

        st.divider()

        section_heading(
            "02 / PREDICTION RESULTS",
            "Machine learning output based on the employee information submitted."
        )

        result_col1, result_col2 = st.columns(2)

        with result_col1:

            st.metric(
                "ESTIMATED ATTRITION PROBABILITY",
                f"{probability * 100:.2f}%"
            )

        with result_col2:

            st.metric(
                "DECISION THRESHOLD",
                f"{threshold * 100:.0f}%"
            )

        st.markdown("### ATTRITION RISK ASSESSMENT")

        if prediction == 1:

            st.error(
                "HIGHER ESTIMATED ATTRITION RISK"
            )

            st.write(
                "The estimated probability is at or above the "
                "configured model decision threshold."
            )

        else:

            st.success(
                "LOWER ESTIMATED ATTRITION RISK"
            )

            st.write(
                "The estimated probability is below the "
                "configured model decision threshold."
            )

        st.progress(
            float(probability),
            text=f"Estimated probability: {probability * 100:.2f}%"
        )

        # ----------------------------------------------------
        # EMPLOYEE DETAILS
        # ----------------------------------------------------

        section_heading(
            "03 / EMPLOYEE DETAILS",
            "Review the information submitted for this prediction."
        )

        with st.expander("VIEW SUBMITTED EMPLOYEE INFORMATION"):

            display_data = pd.DataFrame(
                list(input_values.items()),
                columns=["Employee Attribute", "Entered Value"]
            )

            st.dataframe(
                display_data,
                use_container_width=True,
                hide_index=True
            )

        # ----------------------------------------------------
        # DOWNLOAD REPORT
        # ----------------------------------------------------

        section_heading(
            "04 / DOWNLOAD REPORT",
            "Export the employee prediction result as a CSV file."
        )

        report = employee.copy()

        report["estimated_attrition_probability"] = round(
            probability, 4
        )

        report["decision_threshold"] = threshold

        report["predicted_attrition"] = (
            "Yes" if prediction == 1 else "No"
        )

        csv_data = report.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="DOWNLOAD PREDICTION REPORT",
            data=csv_data,
            file_name="employee_attrition_prediction.csv",
            mime="text/csv",
            use_container_width=True
        )

    except Exception as error:

        st.error(f"Prediction failed: {error}")


# ============================================================
# FOOTER
# ============================================================

st.html("""
<div class="footer">
    HR INTELLIGENCE SYSTEM &nbsp; | &nbsp;
    EMPLOYEE ATTRITION PREDICTION &nbsp; | &nbsp;
    MACHINE LEARNING MODULE
</div>
""")
