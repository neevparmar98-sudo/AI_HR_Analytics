
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path

# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    BASE_DIR / "data" / "processed" /
    "employee_attrition_cleaned.csv"
)

REPORT_DIR = BASE_DIR / "reports"

CHART_DIR = REPORT_DIR / "charts"

REPORT_DIR.mkdir(parents=True, exist_ok=True)
CHART_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")


# ==========================================
# 2. LOAD DATA
# ==========================================

def load_data():

    df = pd.read_csv(INPUT_FILE)

    print("=" * 65)
    print("       HR ANALYTICS - EXPLORATORY DATA ANALYSIS")
    print("=" * 65)

    print("\nDataset loaded successfully.")
    print("Total Employees:", len(df))
    print("Total Columns:", len(df.columns))

    return df


# ==========================================
# 3. ATTRITION METRICS
# ==========================================

def attrition_metrics(df):

    total_employees = len(df)

    attrition_count = (df["attrition"] == "Yes").sum()

    retained_count = (df["attrition"] == "No").sum()

    attrition_rate = (
        attrition_count / total_employees
    ) * 100

    print("\n1. OVERALL ATTRITION ANALYSIS")
    print("-" * 45)

    print("Total Employees:", total_employees)
    print("Employees Left:", attrition_count)
    print("Employees Stayed:", retained_count)

    print("Attrition Rate:", round(attrition_rate, 2), "%")

    summary = pd.DataFrame({
        "Metric": [
            "Total Employees",
            "Employees Left",
            "Employees Stayed",
            "Attrition Rate"
        ],
        "Value": [
            total_employees,
            attrition_count,
            retained_count,
            round(attrition_rate, 2)
        ]
    })

    summary.to_csv(
        REPORT_DIR / "overall_attrition_summary.csv",
        index=False
    )


# ==========================================
# 4. DEPARTMENT ANALYSIS
# ==========================================

def department_analysis(df):

    result = (
        df.groupby("department")
        .agg(
            total_employees=("attrition", "size"),
            employees_left=(
                "attrition",
                lambda x: (x == "Yes").sum()
            )
        )
    )

    result["attrition_rate"] = (
        result["employees_left"] /
        result["total_employees"] * 100
    ).round(2)

    print("\n2. DEPARTMENT-WISE ATTRITION")
    print("-" * 45)

    print(result.sort_values(
        "attrition_rate", ascending=False
    ))

    result.to_csv(
        REPORT_DIR / "department_analysis.csv"
    )

    plt.figure(figsize=(9, 5))

    sns.barplot(
        data=result.reset_index(),
        x="department",
        y="attrition_rate"
    )

    plt.title("Department-wise Attrition Rate")
    plt.xlabel("Department")
    plt.ylabel("Attrition Rate (%)")

    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "department_attrition.png",
        dpi=300
    )

    plt.close()


# ==========================================
# 5. OVERTIME ANALYSIS
# ==========================================

def overtime_analysis(df):

    result = (
        df.groupby("overtime")
        .agg(
            total_employees=("attrition", "size"),
            employees_left=(
                "attrition",
                lambda x: (x == "Yes").sum()
            )
        )
    )

    result["attrition_rate"] = (
        result["employees_left"] /
        result["total_employees"] * 100
    ).round(2)

    print("\n3. OVERTIME ANALYSIS")
    print("-" * 45)

    print(result)

    result.to_csv(
        REPORT_DIR / "overtime_analysis.csv"
    )

    plt.figure(figsize=(8, 5))

    sns.barplot(
        data=result.reset_index(),
        x="overtime",
        y="attrition_rate"
    )

    plt.title("Attrition Rate by Overtime")
    plt.xlabel("Overtime")
    plt.ylabel("Attrition Rate (%)")

    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "overtime_attrition.png",
        dpi=300
    )

    plt.close()


# ==========================================
# 6. JOB ROLE ANALYSIS
# ==========================================

def job_role_analysis(df):

    result = (
        df.groupby("jobrole")
        .agg(
            total_employees=("attrition", "size"),
            employees_left=(
                "attrition",
                lambda x: (x == "Yes").sum()
            )
        )
    )

    result["attrition_rate"] = (
        result["employees_left"] /
        result["total_employees"] * 100
    ).round(2)

    result = result.sort_values(
        "attrition_rate", ascending=False
    )

    print("\n4. JOB ROLE ANALYSIS")
    print("-" * 45)

    print(result)

    result.to_csv(
        REPORT_DIR / "job_role_analysis.csv"
    )

    plt.figure(figsize=(11, 6))

    sns.barplot(
        data=result.reset_index(),
        x="attrition_rate",
        y="jobrole"
    )

    plt.title("Attrition Rate by Job Role")
    plt.xlabel("Attrition Rate (%)")
    plt.ylabel("Job Role")

    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "job_role_attrition.png",
        dpi=300
    )

    plt.close()


# ==========================================
# 7. SALARY ANALYSIS
# ==========================================

def salary_analysis(df):

    result = (
        df.groupby("attrition")["monthlyincome"]
        .agg(["count", "mean", "median"])
        .round(2)
    )

    print("\n5. SALARY ANALYSIS")
    print("-" * 45)

    print(result)

    result.to_csv(
        REPORT_DIR / "salary_analysis.csv"
    )

    plt.figure(figsize=(8, 5))

    sns.boxplot(
        data=df,
        x="attrition",
        y="monthlyincome"
    )

    plt.title("Monthly Income vs Attrition")
    plt.xlabel("Attrition")
    plt.ylabel("Monthly Income")

    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "salary_attrition.png",
        dpi=300
    )

    plt.close()


# ==========================================
# 8. SATISFACTION ANALYSIS
# ==========================================

def satisfaction_analysis(df):

    result = (
        df.groupby("jobsatisfaction")
        .agg(
            total_employees=("attrition", "size"),
            employees_left=(
                "attrition",
                lambda x: (x == "Yes").sum()
            )
        )
    )

    result["attrition_rate"] = (
        result["employees_left"] /
        result["total_employees"] * 100
    ).round(2)

    print("\n6. JOB SATISFACTION ANALYSIS")
    print("-" * 45)

    print(result)

    result.to_csv(
        REPORT_DIR / "satisfaction_analysis.csv"
    )

    plt.figure(figsize=(8, 5))

    sns.barplot(
        data=result.reset_index(),
        x="jobsatisfaction",
        y="attrition_rate"
    )

    plt.title("Job Satisfaction vs Attrition")
    plt.xlabel("Job Satisfaction (1-4)")
    plt.ylabel("Attrition Rate (%)")

    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "satisfaction_attrition.png",
        dpi=300
    )

    plt.close()


# ==========================================
# 9. AGE GROUP ANALYSIS
# ==========================================

def age_analysis(df):

    df = df.copy()

    df["age_group"] = pd.cut(
        df["age"],
        bins=[17, 25, 35, 45, 55, 65],
        labels=[
            "18-25",
            "26-35",
            "36-45",
            "46-55",
            "56-65"
        ]
    )

    result = (
        df.groupby("age_group", observed=False)
        .agg(
            total_employees=("attrition", "size"),
            employees_left=(
                "attrition",
                lambda x: (x == "Yes").sum()
            )
        )
    )

    result["attrition_rate"] = (
        result["employees_left"] /
        result["total_employees"] * 100
    ).round(2)

    print("\n7. AGE GROUP ANALYSIS")
    print("-" * 45)

    print(result)

    result.to_csv(
        REPORT_DIR / "age_analysis.csv"
    )

    plt.figure(figsize=(9, 5))

    sns.barplot(
        data=result.reset_index(),
        x="age_group",
        y="attrition_rate"
    )

    plt.title("Attrition Rate by Age Group")
    plt.xlabel("Age Group")
    plt.ylabel("Attrition Rate (%)")

    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "age_attrition.png",
        dpi=300
    )

    plt.close()


# ==========================================
# 10. WORK-LIFE BALANCE ANALYSIS
# ==========================================

def worklife_analysis(df):

    result = (
        df.groupby("worklifebalance")
        .agg(
            total_employees=("attrition", "size"),
            employees_left=(
                "attrition",
                lambda x: (x == "Yes").sum()
            )
        )
    )

    result["attrition_rate"] = (
        result["employees_left"] /
        result["total_employees"] * 100
    ).round(2)

    print("\n8. WORK-LIFE BALANCE ANALYSIS")
    print("-" * 45)

    print(result)

    result.to_csv(
        REPORT_DIR / "worklife_analysis.csv"
    )

    plt.figure(figsize=(8, 5))

    sns.barplot(
        data=result.reset_index(),
        x="worklifebalance",
        y="attrition_rate"
    )

    plt.title("Work-Life Balance vs Attrition")
    plt.xlabel("Work-Life Balance (1-4)")
    plt.ylabel("Attrition Rate (%)")

    plt.tight_layout()

    plt.savefig(
        CHART_DIR / "worklife_attrition.png",
        dpi=300
    )

    plt.close()


# ==========================================
# 11. MAIN EXECUTION
# ==========================================

def main():

    df = load_data()

    attrition_metrics(df)

    department_analysis(df)

    overtime_analysis(df)

    job_role_analysis(df)

    salary_analysis(df)

    satisfaction_analysis(df)

    age_analysis(df)

    worklife_analysis(df)

    print("\n" + "=" * 65)
    print("       EXPLORATORY DATA ANALYSIS COMPLETED")
    print("=" * 65)

    print("\nReports saved in:", REPORT_DIR)
    print("Charts saved in:", CHART_DIR)


if __name__ == "__main__":
    main()
