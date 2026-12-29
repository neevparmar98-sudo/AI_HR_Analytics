
# AI HR Analytics & Intelligence System

An interactive HR analytics platform that combines data analytics, machine learning, and Generative AI to explore employee attrition, understand workforce patterns, and support HR analysis.

## Project Overview

The AI HR Analytics & Intelligence System is built using the IBM HR Analytics Employee Attrition dataset.

It provides an integrated platform for:
- Workforce analytics and visualization.
- Employee attrition analysis.
- Machine learning-based attrition risk estimation.
- AI-powered HR question answering.
- PDF report generation.

## Key Features

### 1. HR Overview Dashboard
- Overall workforce KPIs.
- Employee distribution.
- Attrition overview.
- Department and overtime analysis.

### 2. Employee Analytics
- Department-wise analysis.
- Job role analysis.
- Salary and satisfaction analysis.
- Work-life balance insights.

### 3. Attrition Prediction
- Machine learning-based predictions.
- Employee-level risk estimation.
- Risk probability visualization.
- Batch prediction support.

### 4. AI HR Assistant
- Gemini-powered conversational assistant.
- Dataset-grounded HR questions and answers.
- Follow-up conversation support.
- PDF export of AI conversations.

## Technology Stack

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- Scikit-learn
- MySQL
- Google Gemini API
- ReportLab

## Machine Learning

Models explored:
- Logistic Regression
- Random Forest

The project uses preprocessing pipelines, categorical encoding, feature scaling, class imbalance handling, and threshold evaluation.

The Logistic Regression model was selected for its stronger attrition detection performance in the evaluated dataset.

## Dataset

IBM HR Analytics Employee Attrition dataset.

- Total records: 1,470
- Original columns: 35
- Columns after cleaning: 32
- Employees who left: 237
- Employees who stayed: 1,233

Note: This is a synthetic educational dataset, not actual IBM employee records.

## Project Structure

```text
AI_HR_Analytics/
├── data/
├── database/
├── notebooks/
├── src/
├── models/
├── dashboard/
│   ├── app.py
│   ├── components.py
│   └── pages/
├── reports/
├── tests/
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository:

   git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate into the project:

   cd AI_HR_Analytics

3. Create a virtual environment:

   python -m venv venv

4. Activate it on Windows PowerShell:

   .\venv\Scripts\Activate.ps1

5. Install dependencies:

   pip install -r requirements.txt

## Environment Variables

Create a `.env` file in the project root:

GEMINI_API_KEY=YOUR_GEMINI_API_KEY

Never upload your actual API key to GitHub.

## Run the Application

From the project root, run:

streamlit run dashboard/App.py

## Disclaimer

This project is developed for educational and analytical purposes.

The dataset is synthetic. Model predictions are estimates and should not be treated as definitive conclusions about individual employees.

The system is intended for analytical exploration and decision support, not automated employment decisions.

## Author

Nive Parmar

B.E. Data Engineering Student

Aspiring Data Analyst
