
import os
import time
import io
import re

from pathlib import Path
from datetime import datetime
from xml.sax.saxutils import escape

import pandas as pd
import streamlit as st

from dotenv import load_dotenv
from google import genai
from google.genai import types

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable
)

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI HR Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# ASTRA DARK THEME - PAGE 3 DESIGN
# ============================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #060b16;
    --panel: #0d192b;
    --panel-light: #12233b;
    --blue: #42a5ff;
    --cyan: #55d6ff;
    --text: #ffffff;
    --border: rgba(105, 170, 255, 0.17);
}

/* ============================================================
   APPLICATION BACKGROUND
============================================================ */

html, body, [data-testid="stAppViewContainer"] {
    background-color: #060b16 !important;
}

.stApp {
    background:
        radial-gradient(
            circle at 10% 0%,
            rgba(24, 103, 180, 0.19),
            transparent 32%
        ),
        radial-gradient(
            circle at 90% 10%,
            rgba(0, 183, 255, 0.10),
            transparent 28%
        ),
        linear-gradient(
            135deg,
            #060b16 0%,
            #091426 48%,
            #060b16 100%
        ) !important;

    font-family: 'Inter', sans-serif !important;
    color: #ffffff !important;
}

[data-testid="stMain"] {
    background: transparent !important;
}

[data-testid="stMainBlockContainer"],
.block-container {
    max-width: 1600px !important;
    padding-top: 4.5rem !important;
    padding-bottom: 3rem !important;
}

header[data-testid="stHeader"] {
    background: rgba(6, 11, 22, 0.92) !important;
}

/* ============================================================
   SIDEBAR
============================================================ */

[data-testid="stSidebar"] {
    background:
        linear-gradient(
            180deg,
            #0d1b30 0%,
            #081321 100%
        ) !important;

    border-right: 1px solid rgba(66, 165, 255, 0.18);
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] li {
    color: #ffffff !important;
    font-weight: 700 !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] h4 {
    color: #ffffff !important;
    font-weight: 800 !important;
}

/* ============================================================
   GENERAL TEXT
============================================================ */

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp p,
.stApp li,
.stApp label,
.stApp [data-testid="stMarkdownContainer"] {
    color: #ffffff;
}

[data-testid="stMarkdownContainer"] p {
    color: #ffffff !important;
}

/* ============================================================
   HERO CARD
============================================================ */

.st-key-hero-card {
    background:
        linear-gradient(
            120deg,
            #10223c 0%,
            #15395e 52%,
            #0b1b31 100%
        ) !important;

    border: 1px solid rgba(90, 170, 255, 0.35) !important;
    border-radius: 23px !important;
    padding: 35px 42px 38px 42px !important;

    box-shadow:
        0 18px 45px rgba(0, 0, 0, 0.30),
        inset 0 1px 0 rgba(255, 255, 255, 0.07);

    margin-bottom: 24px !important;
}

.hero-label {
    color: #ffffff !important;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.hero-title {
    color: #ffffff !important;
    font-size: 38px;
    font-weight: 800;
    letter-spacing: -1.2px;
    line-height: 1.2;
    margin-top: 12px;
    margin-bottom: 12px;
}

.hero-subtitle {
    color: #ffffff !important;
    font-size: 15px;
    font-weight: 500;
    line-height: 1.8;
    max-width: 850px;
}

/* ============================================================
   SECTION HEADINGS
============================================================ */

.section-title {
    color: #ffffff !important;
    font-size: 20px;
    font-weight: 800;
    margin-top: 25px;
    margin-bottom: 7px;
}

.section-subtitle {
    color: #ffffff !important;
    font-size: 13px;
    font-weight: 500;
    margin-bottom: 18px;
}

/* ============================================================
   KPI CARDS
============================================================ */

.st-key-kpi-total,
.st-key-kpi-left,
.st-key-kpi-stayed,
.st-key-kpi-rate {
    background:
        linear-gradient(
            135deg,
            #142b48 0%,
            #0a192c 100%
        ) !important;

    border: 1px solid rgba(105, 170, 255, 0.25) !important;
    border-radius: 17px !important;
    padding: 19px 21px !important;
    min-height: 115px;

    box-shadow:
        0 10px 28px rgba(0, 0, 0, 0.20);

    transition: all 0.25s ease;
}

.st-key-kpi-total:hover,
.st-key-kpi-left:hover,
.st-key-kpi-stayed:hover,
.st-key-kpi-rate:hover {
    border-color: rgba(66, 165, 255, 0.65) !important;
    transform: translateY(-3px);
}

.kpi-label {
    color: #ffffff !important;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.kpi-value {
    color: #ffffff !important;
    font-size: 27px;
    font-weight: 800;
    margin-top: 9px;
}

.kpi-note {
    color: #ffffff !important;
    font-size: 11px;
    font-weight: 600;
    margin-top: 5px;
}

/* ============================================================
   BUTTONS
============================================================ */

.stButton > button,
[data-testid="stFormSubmitButton"] button {
    background:
        linear-gradient(
            135deg,
            #1479d0,
            #14539b
        ) !important;

    color: #ffffff !important;
    border: 1px solid rgba(105, 190, 255, 0.40) !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 9px 14px !important;
    transition: all 0.25s ease;
}

.stButton > button:hover,
[data-testid="stFormSubmitButton"] button:hover {
    background:
        linear-gradient(
            135deg,
            #2196f3,
            #1766b5
        ) !important;

    color: #ffffff !important;
    border-color: #55d6ff !important;
    transform: translateY(-2px);

    box-shadow:
        0 8px 20px rgba(20, 121, 208, 0.25);
}

/* ============================================================
   TEXT INPUTS
============================================================ */

.stTextInput input,
[data-testid="stTextInput"] input {
    background-color: #10233b !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    border: 1px solid #35577e !important;
    border-radius: 10px !important;
    caret-color: #55d6ff !important;
}

.stTextInput input:focus,
[data-testid="stTextInput"] input:focus {
    background-color: #10233b !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    border: 1px solid #42a5ff !important;

    box-shadow:
        0 0 0 2px rgba(66, 165, 255, 0.20) !important;
}

.stTextInput input::placeholder,
[data-testid="stTextInput"] input::placeholder {
    color: #c4d5e8 !important;
    -webkit-text-fill-color: #c4d5e8 !important;
    opacity: 1 !important;
}

/* ============================================================
   CHAT MESSAGES
============================================================ */

[data-testid="stChatMessage"] {
    background:
        linear-gradient(
            135deg,
            rgba(18, 35, 59, 0.98),
            rgba(10, 25, 44, 0.98)
        ) !important;

    border: 1px solid rgba(105, 170, 255, 0.25) !important;
    border-radius: 16px !important;
    padding: 18px !important;
    margin-bottom: 14px !important;

    box-shadow:
        0 8px 22px rgba(0, 0, 0, 0.15);
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] strong,
[data-testid="stChatMessage"] span {
    color: #ffffff !important;
    line-height: 1.75;
}

[data-testid="stChatMessage"] h1,
[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3,
[data-testid="stChatMessage"] h4 {
    color: #ffffff !important;
    font-weight: 800 !important;
}

/* ============================================================
   CHAT INPUT
============================================================ */

[data-testid="stChatInput"] {
    background-color: #10233b !important;
    border: 1px solid #35577e !important;
    border-radius: 14px !important;

    box-shadow:
        0 8px 25px rgba(0, 0, 0, 0.20) !important;
}

[data-testid="stChatInput"] > div {
    background-color: #10233b !important;
    border-radius: 14px !important;
}

[data-testid="stChatInput"] textarea {
    background-color: #10233b !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    caret-color: #55d6ff !important;
    border: none !important;
    box-shadow: none !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #c4d5e8 !important;
    -webkit-text-fill-color: #c4d5e8 !important;
    opacity: 1 !important;
}

[data-testid="stChatInput"]:focus-within {
    border: 1px solid #42a5ff !important;

    box-shadow:
        0 0 0 2px rgba(66, 165, 255, 0.18) !important;
}

[data-testid="stChatInput"] button {
    background: transparent !important;
    color: #55d6ff !important;
    border: none !important;
}

[data-testid="stChatInput"] button:hover {
    color: #ffffff !important;
    background: rgba(66, 165, 255, 0.15) !important;
}

/* ============================================================
   WELCOME CONTAINER
============================================================ */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: transparent;
}

[data-testid="stVerticalBlockBorderWrapper"]:has(
    [data-testid="stMarkdownContainer"] h3
) {
    border-color: rgba(105, 170, 255, 0.25) !important;
    border-radius: 15px !important;
}

/* ============================================================
   EXPANDERS
============================================================ */

[data-testid="stExpander"] {
    background:
        linear-gradient(
            135deg,
            #10233b,
            #0b192c
        ) !important;

    border: 1px solid rgba(105, 170, 255, 0.25) !important;
    border-radius: 13px !important;
}

[data-testid="stExpander"] summary {
    color: #ffffff !important;
    font-weight: 700 !important;
}

[data-testid="stExpander"] p,
[data-testid="stExpander"] li {
    color: #ffffff !important;
}

/* ============================================================
   ALERTS
============================================================ */

.stAlert {
    background: #10233b !important;
    border: 1px solid rgba(66, 165, 255, 0.25) !important;
    border-radius: 12px !important;
}

.stAlert p,
.stAlert span {
    color: #ffffff !important;
}

/* ============================================================
   METRICS
============================================================ */

[data-testid="stMetric"] {
    background: linear-gradient(
        135deg,
        #142b48,
        #0a192c
    ) !important;

    border: 1px solid rgba(105, 170, 255, 0.20);
    border-radius: 12px;
    padding: 12px;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"],
[data-testid="stMetricDelta"] {
    color: #ffffff !important;
}

/* ============================================================
   DIVIDERS
============================================================ */

hr {
    border-color: rgba(105, 170, 255, 0.20) !important;
}

/* ============================================================
   FOOTER
============================================================ */

.footer {
    text-align: center;
    color: #ffffff !important;
    font-size: 12px;
    font-weight: 600;
    padding: 25px 0 10px;
    border-top: 1px solid rgba(105, 170, 255, 0.15);
    margin-top: 40px;
}

/* ============================================================
   RESPONSIVE DESIGN
============================================================ */

@media (max-width: 768px) {

    .block-container,
    [data-testid="stMainBlockContainer"] {
        padding-top: 1.5rem !important;
    }

    .st-key-hero-card {
        padding: 25px 22px !important;
    }

    .hero-title {
        font-size: 28px;
    }

    .hero-subtitle {
        font-size: 13px;
    }

    .kpi-value {
        font-size: 23px;
    }
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# PROJECT CONFIGURATION
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

load_dotenv(PROJECT_ROOT / ".env", override=True)

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "employee_attrition_cleaned.csv"
)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()

try:
    if "GEMINI_API_KEY" in st.secrets:
        GEMINI_API_KEY = str(
            st.secrets["GEMINI_API_KEY"]
        ).strip()
except Exception:
    pass

DEFAULT_MODEL = "gemini-3.5-flash-lite"

MAX_RETRIES = 3


# ============================================================
# DATA LOADING
# ============================================================

@st.cache_data
def load_data():

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    data = pd.read_csv(DATA_PATH)

    data.columns = (
        data.columns
        .str.strip()
        .str.lower()
    )

    if "attrition" not in data.columns:
        raise ValueError(
            "The dataset does not contain an attrition column."
        )

    return data


try:
    df = load_data()

except Exception as error:
    st.error(f"Unable to load HR dataset: {error}")
    st.stop()


# ============================================================
# ANALYTICS FUNCTIONS
# ============================================================

def calculate_attrition_rate(data):

    attrition = (
        data["attrition"]
        .astype(str)
        .str.strip()
        .str.lower()
    )

    return round(
        (attrition == "yes").mean() * 100,
        2
    )


def grouped_attrition(data, column):

    if column not in data.columns:
        return "Column unavailable."

    temp = data.copy()

    temp["attrition_flag"] = (
        temp["attrition"]
        .astype(str)
        .str.strip()
        .str.lower()
        .eq("yes")
    )

    result = (
        temp.groupby(column, dropna=False)
        .agg(
            total_employees=("attrition_flag", "size"),
            employees_left=("attrition_flag", "sum"),
            attrition_rate=("attrition_flag", "mean")
        )
        .reset_index()
    )

    result["attrition_rate"] = (
        result["attrition_rate"] * 100
    ).round(2)

    result = result.sort_values(
        "attrition_rate",
        ascending=False
    )

    return result.to_string(index=False)


# ============================================================
# BUILD DATASET CONTEXT
# ============================================================

def build_dataset_context(data):

    total_employees = len(data)

    attrition_values = (
        data["attrition"]
        .astype(str)
        .str.strip()
        .str.lower()
    )

    employees_left = int(
        (attrition_values == "yes").sum()
    )

    employees_stayed = int(
        (attrition_values == "no").sum()
    )

    context = f"""
HR ANALYTICS DATASET

Dataset: IBM HR Analytics Employee Attrition sample.
This is a synthetic educational dataset.

Total employees: {total_employees}
Employees who left: {employees_left}
Employees who stayed: {employees_stayed}
Overall attrition rate: {calculate_attrition_rate(data)}%

DEPARTMENT ATTRITION:
{grouped_attrition(data, "department")}

OVERTIME ATTRITION:
{grouped_attrition(data, "overtime")}

JOB ROLE ATTRITION:
{grouped_attrition(data, "jobrole")}

GENDER ATTRITION:
{grouped_attrition(data, "gender")}

JOB SATISFACTION ATTRITION:
{grouped_attrition(data, "jobsatisfaction")}

WORK-LIFE BALANCE ATTRITION:
{grouped_attrition(data, "worklifebalance")}

BUSINESS TRAVEL ATTRITION:
{grouped_attrition(data, "businesstravel")}
"""

    if "monthlyincome" in data.columns:
        context += (
            "\nAverage monthly income: "
            f"{data['monthlyincome'].mean():.2f}"
        )

    if "age" in data.columns:
        context += (
            "\nAverage employee age: "
            f"{data['age'].mean():.2f}"
        )

    if "yearsatcompany" in data.columns:
        context += (
            "\nAverage years at company: "
            f"{data['yearsatcompany'].mean():.2f}"
        )

    context += """

IMPORTANT LIMITATIONS:

- This is a synthetic educational dataset.
- Do not invent statistics or employee records.
- Do not invent monthly or yearly attrition trends.
- Correlation does not prove causation.
- Distinguish observed data from recommendations.
- Use aggregate information rather than identifying employees.
"""

    return context


DATASET_CONTEXT = build_dataset_context(df)


# ============================================================
# GEMINI CLIENT
# ============================================================

def get_gemini_client():

    if not GEMINI_API_KEY:
        raise ValueError(
            "Gemini API key is missing. "
            "Please check the .env file in your project root."
        )

    return genai.Client(
        api_key=GEMINI_API_KEY
    )


# ============================================================
# ERROR CLASSIFICATION
# ============================================================

def classify_gemini_error(error):

    error_text = str(error).lower()

    if any(code in error_text for code in [
        "503",
        "unavailable",
        "high demand",
        "overloaded"
    ]):
        return (
            "Gemini's servers are temporarily experiencing "
            "high demand. Please try again shortly."
        )

    if any(code in error_text for code in [
        "429",
        "resource_exhausted",
        "quota",
        "rate limit"
    ]):
        return (
            "Gemini API usage limit reached. "
            "Please check your Google AI Studio quota and billing settings."
        )

    if any(code in error_text for code in [
        "404",
        "not_found",
        "not found"
    ]):
        return (
            "The selected Gemini model was not found or is unavailable "
            "for your API account. Check the model name and availability."
        )

    if any(code in error_text for code in [
        "401",
        "403",
        "api_key_invalid",
        "permission_denied",
        "unauthenticated"
    ]):
        return (
            "Gemini authentication failed. Check your API key "
            "and Google AI Studio project permissions."
        )

    if any(code in error_text for code in [
        "500",
        "502",
        "504",
        "internal",
        "deadline exceeded",
        "timed out",
        "timeout"
    ]):
        return (
            "Gemini is temporarily experiencing a server or network "
            "problem. Please try again later."
        )

    return (
        "An unexpected Gemini API error occurred. "
        "Check the technical detail below."
    )


# ============================================================
# GEMINI GENERATION WITH AUTOMATIC RETRIES
# ============================================================

def generate_content_with_retry(
    client,
    model_name,
    contents,
    config
):

    last_error = None

    retryable_errors = [
        "503",
        "unavailable",
        "high demand",
        "overloaded",
        "429",
        "resource_exhausted",
        "rate limit",
        "500",
        "502",
        "504",
        "internal",
        "deadline exceeded",
        "timed out",
        "timeout"
    ]

    for attempt in range(MAX_RETRIES):

        try:

            response = client.models.generate_content(
                model=model_name,
                contents=contents,
                config=config
            )

            if not response.text:
                raise RuntimeError(
                    "Gemini returned an empty response."
                )

            return response

        except Exception as error:

            last_error = error
            error_text = str(error).lower()

            should_retry = any(
                code in error_text
                for code in retryable_errors
            )

            if not should_retry:
                raise

            if attempt < MAX_RETRIES - 1:

                wait_time = 2 ** attempt
                time.sleep(wait_time)

            else:
                raise last_error



def generate_ai_response(
    question,
    chat_history,
    model_name
):

    client = get_gemini_client()

    system_prompt = f"""
You are an experienced HR Analytics Assistant.

Help users understand:
- Employee attrition
- Workforce behaviour
- Employee satisfaction
- Department performance
- Employee retention
- HR analytics and business recommendations

Use this dataset as your primary information source:

{DATASET_CONTEXT}

CONVERSATION RULES:

1. Remember and understand previous messages in the current conversation.
2. Interpret follow-up questions using the previous conversation.
3. If the user says "that department", "those employees",
   "why is that happening", or similar phrases, use the
   relevant context from previous messages.
4. Do not ask the user to repeat information already provided.
5. Answer using the supplied dataset information.
6. Never invent statistics or trends.
7. Explain percentages in simple language.
8. Do not claim correlation proves causation.
9. Give practical HR recommendations.
10. Clearly identify recommendations as suggestions.
11. Say when information is unavailable.
12. Never recommend firing or disadvantaging employees
    based on an AI prediction.
13. Treat predictions as estimates, not facts.
14. Keep answers professional and structured.
15. Use headings and bullet points where useful.
16. Never pretend synthetic data represents real employees.
"""

    # Keep the latest 20 messages (approximately 10 exchanges).
    recent_history = chat_history[-20:]

    conversation_contents = []

    for message in recent_history:

        role = (
            "model"
            if message["role"] == "assistant"
            else "user"
        )

        conversation_contents.append(
            types.Content(
                role=role,
                parts=[
                    types.Part.from_text(
                        text=message["content"]
                    )
                ]
            )
        )

    # Add the latest question.
    conversation_contents.append(
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(
                    text=question
                )
            ]
        )
    )

    response = generate_content_with_retry(
        client=client,
        model_name=model_name,
        contents=conversation_contents,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.3,
            max_output_tokens=2048
        )
    )

    return response.text



# ============================================================
# PDF REPORT GENERATOR
# ============================================================

def convert_markdown_to_pdf(content, styles):

    story = []

    for line in content.split("\n"):

        line = line.strip()

        if not line:
            story.append(Spacer(1, 4))
            continue

        # Headings
        if line.startswith("### "):
            story.append(
                Paragraph(
                    escape(line[4:]),
                    styles["h3_custom"]
                )
            )

        elif line.startswith("## "):
            story.append(
                Paragraph(
                    escape(line[3:]),
                    styles["h2_custom"]
                )
            )

        elif line.startswith("# "):
            story.append(
                Paragraph(
                    escape(line[2:]),
                    styles["h1_custom"]
                )
            )

        # Bullet points
        elif line.startswith(("- ", "* ")):
            text = escape(line[2:])
            text = re.sub(
                r"\*\*(.*?)\*\*",
                r"<b>\1</b>",
                text
            )

            story.append(
                Paragraph(
                    "&#8226;&nbsp;&nbsp;" + text,
                    styles["bullet_custom"]
                )
            )

        else:
            text = escape(line)

            # Markdown bold
            text = re.sub(
                r"\*\*(.*?)\*\*",
                r"<b>\1</b>",
                text
            )

            story.append(
                Paragraph(
                    text,
                    styles["body_custom"]
                )
            )

    return story


def build_hr_pdf_report(data, chat_history):

    buffer = io.BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=20 * mm,
        bottomMargin=20 * mm,
        title="AI HR Analytics Report",
        author="HR Intelligence System"
    )

    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="h1_custom",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=16,
        leading=21,
        textColor=colors.HexColor("#14539B"),
        spaceBefore=12,
        spaceAfter=8
    ))

    styles.add(ParagraphStyle(
        name="h2_custom",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=13,
        leading=17,
        textColor=colors.HexColor("#14539B"),
        spaceBefore=10,
        spaceAfter=6
    ))

    styles.add(ParagraphStyle(
        name="h3_custom",
        parent=styles["Heading3"],
        fontName="Helvetica-Bold",
        fontSize=11,
        leading=15,
        textColor=colors.HexColor("#1766B5"),
        spaceBefore=8,
        spaceAfter=5
    ))

    styles.add(ParagraphStyle(
        name="body_custom",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=9,
        leading=14,
        textColor=colors.HexColor("#263445"),
        spaceAfter=5
    ))

    styles.add(ParagraphStyle(
        name="bullet_custom",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=9,
        leading=14,
        leftIndent=12,
        textColor=colors.HexColor("#263445"),
        spaceAfter=4
    ))

    styles.add(ParagraphStyle(
        name="report_title",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=23,
        leading=28,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#12345A"),
        spaceAfter=8
    ))

    styles.add(ParagraphStyle(
        name="report_subtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=10,
        leading=15,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#52657A"),
        spaceAfter=15
    ))

    story = []

    # Report heading
    story.append(Paragraph(
        "AI HR ANALYTICS REPORT",
        styles["report_title"]
    ))

    story.append(Paragraph(
        "HR Intelligence System | Gemini AI Assistant",
        styles["report_subtitle"]
    ))

    story.append(HRFlowable(
        width="100%",
        thickness=1,
        color=colors.HexColor("#42A5FF"),
        spaceAfter=15
    ))

    # Dataset summary
    attrition = (
        data["attrition"]
        .astype(str)
        .str.strip()
        .str.lower()
    )

    total = len(data)
    left = int((attrition == "yes").sum())
    stayed = int((attrition == "no").sum())

    rate = calculate_attrition_rate(data)

    report_date = datetime.now().strftime(
        "%d %B %Y, %I:%M %p"
    )

    summary_data = [
        ["REPORT INFORMATION", "VALUE"],
        ["Generated on", report_date],
        ["Dataset", "IBM HR Analytics Employee Attrition Sample"],
        ["Total employees", f"{total:,}"],
        ["Employees left", f"{left:,}"],
        ["Employees stayed", f"{stayed:,}"],
        ["Overall attrition rate", f"{rate}%"],
        ["AI model", st.session_state.gemini_model]
    ]

    summary_table = Table(
        summary_data,
        colWidths=[65 * mm, 100 * mm]
    )

    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#12345A")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("TEXTCOLOR", (0, 1), (-1, -1),
         colors.HexColor("#263445")),
        ("BACKGROUND", (0, 1), (-1, -1),
         colors.HexColor("#F1F6FC")),
        ("GRID", (0, 0), (-1, -1), 0.4,
         colors.HexColor("#D3DFEC")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8)
    ]))

    story.append(summary_table)
    story.append(Spacer(1, 18))

    # Conversation history
    story.append(Paragraph(
        "AI HR ASSISTANT CONVERSATION",
        styles["h1_custom"]
    ))

    story.append(Paragraph(
        f"Total messages: {len(chat_history)}",
        styles["body_custom"]
    ))

    for index, message in enumerate(chat_history, start=1):

        if message["role"] == "user":
            heading = f"Question {index}"
        else:
            heading = f"AI Assistant Response {index}"

        story.append(Paragraph(
            heading,
            styles["h2_custom"]
        ))

        story.extend(convert_markdown_to_pdf(
            message["content"],
            styles
        ))

        story.append(Spacer(1, 8))

    # Disclaimer
    story.append(Paragraph(
        "DATASET LIMITATIONS AND DISCLAIMER",
        styles["h1_custom"]
    ))

    limitations = [
        "The dataset is synthetic and intended for educational purposes.",
        "Historical associations do not establish causation.",
        "AI-generated responses may contain errors and should be verified.",
        "Do not use this report to make hiring, firing, promotion "
        "or other consequential employment decisions.",
        "HR recommendations require appropriate human review."
    ]

    for item in limitations:
        story.append(Paragraph(
            "&#8226;&nbsp;&nbsp;" + escape(item),
            styles["bullet_custom"]
        ))

    story.append(Spacer(1, 15))

    story.append(HRFlowable(
        width="100%",
        thickness=0.7,
        color=colors.HexColor("#D3DFEC")
    ))

    story.append(Paragraph(
        "Generated by HR Intelligence System | "
        "AI HR Analytics Educational Project",
        styles["report_subtitle"]
    ))

    # Page numbers
    def add_page_number(canvas, doc):

        canvas.saveState()

        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(
            colors.HexColor("#52657A")
        )

        canvas.drawString(
            18 * mm,
            10 * mm,
            "AI HR Analytics Report"
        )

        canvas.drawRightString(
            A4[0] - 18 * mm,
            10 * mm,
            f"Page {doc.page}"
        )

        canvas.restoreState()

    document.build(
        story,
        onFirstPage=add_page_number,
        onLaterPages=add_page_number
    )

    buffer.seek(0)

    return buffer.getvalue()




# ============================================================
# SESSION STATE
# ============================================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None

if "gemini_model" not in st.session_state:
    st.session_state.gemini_model = DEFAULT_MODEL

if "gemini_model_input" not in st.session_state:
    st.session_state.gemini_model_input = DEFAULT_MODEL


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("### PEOPLE ANALYTICS")
    st.markdown("## HR Intelligence")

    st.divider()

    st.markdown("### AI CONFIGURATION")

    st.text_input(
        "Gemini Model",
        key="gemini_model_input",
        help="Gemini cloud model identifier."
    )

    st.session_state.gemini_model = (
        st.session_state.gemini_model_input.strip()
    )

    if st.button(
        "CHECK GEMINI CONNECTION",
        use_container_width=True
    ):

        try:

            client = get_gemini_client()

            test_response = generate_content_with_retry(
                client=client,
                model_name=st.session_state.gemini_model,
                contents=(
                    "Reply with exactly: "
                    "Gemini connection successful."
                ),
                config=types.GenerateContentConfig(
                    temperature=0,
                    max_output_tokens=30
                )
            )

            st.success("Gemini is connected successfully.")

            st.caption(
                f"Active model: {st.session_state.gemini_model}"
            )

            st.caption(test_response.text)

        except Exception as error:

            st.error("Gemini connection failed.")

            st.warning(classify_gemini_error(error))

            st.caption(
                f"Technical detail: {str(error)[:500]}"
            )

    st.divider()

    st.markdown("### DATASET INFORMATION")

    st.metric(
        "Total Employees",
        f"{len(df):,}"
    )

    st.metric(
        "Attrition Rate",
        f"{calculate_attrition_rate(df)}%"
    )

    st.metric(
        "Dataset Features",
        f"{df.shape[1]}"
    )

    st.divider()

    if st.button(
        "CLEAR CHAT HISTORY",
        use_container_width=True
    ):

        st.session_state.chat_history = []
        st.session_state.pending_question = None

        st.rerun()

    st.markdown("---")

    st.caption("AI HR ASSISTANT")
    st.caption("Google Gemini Cloud Integration")
    st.caption("Educational Analytics Project")


# ============================================================
# HERO SECTION
# ============================================================

with st.container(key="hero-card"):

    st.markdown(
        '<div class="hero-label">PEOPLE ANALYTICS / GENERATIVE AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="hero-title">AI HR Assistant</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="hero-subtitle">
            Ask questions about employee attrition, workforce
            behaviour, job satisfaction and employee retention.
            Get data-grounded insights and practical HR suggestions.
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# KPI CARDS
# ============================================================

total_employees = len(df)

employees_left = int(
    (
        df["attrition"]
        .astype(str)
        .str.strip()
        .str.lower() == "yes"
    ).sum()
)

employees_stayed = int(
    (
        df["attrition"]
        .astype(str)
        .str.strip()
        .str.lower() == "no"
    ).sum()
)

attrition_rate = calculate_attrition_rate(df)

col1, col2, col3, col4 = st.columns(4)

kpi_data = [
    (
        col1,
        "kpi-total",
        "TOTAL EMPLOYEES",
        f"{total_employees:,}",
        "Dataset records"
    ),
    (
        col2,
        "kpi-left",
        "EMPLOYEES LEFT",
        f"{employees_left:,}",
        "Recorded attrition"
    ),
    (
        col3,
        "kpi-stayed",
        "EMPLOYEES STAYED",
        f"{employees_stayed:,}",
        "No recorded attrition"
    ),
    (
        col4,
        "kpi-rate",
        "ATTRITION RATE",
        f"{attrition_rate}%",
        "Overall dataset rate"
    )
]

for column, card_key, label, value, note in kpi_data:

    with column:

        with st.container(key=card_key):

            st.markdown(
                f'<div class="kpi-label">{label}</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="kpi-value">{value}</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="kpi-note">{note}</div>',
                unsafe_allow_html=True
            )


# ============================================================
# AI ASSISTANT INTRODUCTION
# ============================================================

st.markdown(
    '<div class="section-title">Talk to your HR data</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="section-subtitle">
        Ask a question below or select one of the suggested questions.
        The assistant uses your HR dataset as its analytical context.
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# SUGGESTED QUESTIONS
# ============================================================

st.markdown("### SUGGESTED QUESTIONS")

suggested_questions = [
    "Which department has the highest attrition rate?",
    "How does overtime relate to employee attrition?",
    "Which job roles have the highest attrition?",
    "What factors are associated with employee attrition?",
    "How can HR improve employee retention?",
    "What does the work-life balance data tell us?"
]


def set_pending_question(question):

    st.session_state.pending_question = question


question_columns = st.columns(3)

for index, question in enumerate(suggested_questions):

    with question_columns[index % 3]:

        st.button(
            question,
            key=f"suggested_question_{index}",
            use_container_width=True,
            on_click=set_pending_question,
            args=(question,)
        )


st.divider()


# ============================================================
# CHAT CONVERSATION
# ============================================================

st.markdown("### HR ANALYTICS CONVERSATION")

if not st.session_state.chat_history:

    with st.container(border=True):

        st.markdown("### Welcome to AI HR Assistant")

        st.write(
            """
            I can help you explore employee attrition,
            workforce patterns, job satisfaction and
            employee retention recommendations.

            Start by asking me a question about your HR dataset.
            """
        )


for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ============================================================
# CHAT INPUT
# ============================================================

typed_question = st.chat_input(
    "Ask anything about HR analytics data..."
)

pending_question = st.session_state.pending_question

if pending_question:

    question = pending_question

    st.session_state.pending_question = None

else:

    question = typed_question


# ============================================================
# PROCESS QUESTION
# ============================================================

if question:

    if not GEMINI_API_KEY:

        st.error(
            "Gemini API key is missing. "
            "Check your .env file in the main project folder."
        )

    elif not st.session_state.gemini_model:

        st.error(
            "Please enter a Gemini model name in the sidebar."
        )

    else:

        st.session_state.chat_history.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner(
                "Gemini is analyzing your HR data..."
            ):

                try:

                    answer = generate_ai_response(
                        question=question,
                        chat_history=st.session_state.chat_history[:-1],
                        model_name=st.session_state.gemini_model
                    )

                    st.markdown(answer)

                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as error:

                    st.error(classify_gemini_error(error))

                    st.caption(
                        f"Technical detail: {str(error)[:500]}"
                    )

                    st.info(
                        "Your question remains in the chat history. "
                        "You can submit it again after resolving the issue."
                    )



# ============================================================
# DOWNLOAD HR ANALYTICS REPORT
# ============================================================

st.divider()

st.markdown(
    '<div class="section-title">Export HR Analytics Report</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="section-subtitle">
        Download your complete AI conversation and dataset summary
        as a professionally formatted PDF report.
    </div>
    """,
    unsafe_allow_html=True
)

if st.session_state.chat_history:

    try:

        pdf_report = build_hr_pdf_report(
            df,
            st.session_state.chat_history
        )

        st.download_button(
            label="DOWNLOAD HR REPORT (PDF)",
            data=pdf_report,
            file_name="AI_HR_Analytics_Report.pdf",
            mime="application/pdf",
            use_container_width=True,
            key="download_hr_pdf"
        )

    except Exception as error:

        st.error("Unable to generate the PDF report.")

        st.caption(
            f"Technical detail: {str(error)[:500]}"
        )

else:

    st.info(
        "Start a conversation with the AI HR Assistant "
        "to generate your PDF report."
    )


# ============================================================
# DATASET TRANSPARENCY
# ============================================================

st.divider()

with st.expander("ABOUT THE AI ASSISTANT AND DATASET"):

    st.markdown(
        """
        **AI technology**

        This page connects to Google's Gemini cloud AI service.
        The model is configured in the sidebar.

        **Dataset**

        The assistant uses the cleaned IBM HR Analytics Employee
        Attrition sample containing 1,470 employee records.

        **Important limitations**

        - The dataset is synthetic and intended for education.
        - The data does not establish why an employee leaves.
        - The dataset does not support monthly attrition trends.
        - AI-generated answers may contain errors.
        - Recommendations should be reviewed by a qualified
          human decision-maker.
        - Do not use AI predictions to make hiring, firing,
          promotion or other consequential employment decisions.
        """
    )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
        HR INTELLIGENCE SYSTEM
        &nbsp; | &nbsp;
        AI HR ASSISTANT
    </div>
    """,
    unsafe_allow_html=True
)
