
import pandas as pd
from pathlib import Path

# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    BASE_DIR / "data" / "raw" /
    "employee_attrition.csv"
)

OUTPUT_FILE = (
    BASE_DIR / "data" / "processed" /
    "employee_attrition_cleaned.csv"
)


# ==========================================
# 2. DATA CLEANING FUNCTION
# ==========================================

def clean_data():

    print("=" * 65)
    print("          HR ANALYTICS - DATA CLEANING")
    print("=" * 65)

    # Load original dataset
    df = pd.read_csv(INPUT_FILE)

    original_rows = len(df)
    original_columns = len(df.columns)

    print("\n1. ORIGINAL DATASET")
    print("-" * 45)
    print("Rows:", original_rows)
    print("Columns:", original_columns)

    # --------------------------------------
    # Standardise column names
    # --------------------------------------

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(r"[^a-z0-9]+", "_", regex=True)
        .str.strip("_")
    )

    # --------------------------------------
    # Standardise text values
    # --------------------------------------

    for column in df.select_dtypes(
        include=["object", "str"]
    ).columns:

        df[column] = df[column].str.strip()

    # --------------------------------------
    # Remove duplicate records
    # --------------------------------------

    duplicate_count = df.duplicated().sum()

    df = df.drop_duplicates()

    # --------------------------------------
    # Check missing values
    # --------------------------------------

    missing_before = df.isnull().sum().sum()

    # No automatic filling of missing values.
    # This dataset should have zero missing values.

    # --------------------------------------
    # Validate target column
    # --------------------------------------

    if "attrition" not in df.columns:
        raise ValueError("Attrition column not found!")

    df["attrition"] = df["attrition"].str.title()

    if not df["attrition"].isin(["Yes", "No"]).all():
        raise ValueError("Unexpected values in Attrition column!")

    # --------------------------------------
    # Remove constant columns
    # --------------------------------------

    constant_columns = [
        column
        for column in df.columns
        if df[column].nunique(dropna=False) <= 1
    ]

    df = df.drop(columns=constant_columns)

    # --------------------------------------
    # Validate employee identifier
    # --------------------------------------

    if "employee_number" in df.columns:
        if df["employee_number"].duplicated().any():
            raise ValueError("EmployeeNumber contains duplicates!")

    # --------------------------------------
    # Final data quality checks
    # --------------------------------------

    missing_after = df.isnull().sum().sum()
    remaining_duplicates = df.duplicated().sum()

    if missing_after > 0:
        raise ValueError(
            "Missing values detected. Review the dataset."
        )

    if remaining_duplicates > 0:
        raise ValueError(
            "Duplicate records detected."
        )

    # --------------------------------------
    # Save processed dataset
    # --------------------------------------

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(OUTPUT_FILE, index=False)

    # --------------------------------------
    # Print cleaning report
    # --------------------------------------

    print("\n2. CLEANING SUMMARY")
    print("-" * 45)

    print("Original Rows:", original_rows)
    print("Original Columns:", original_columns)

    print("Duplicates Removed:", duplicate_count)

    print("Missing Values Before:", missing_before)
    print("Missing Values After:", missing_after)

    print("Constant Columns Removed:", constant_columns)

    print("\n3. FINAL DATASET")
    print("-" * 45)

    print("Final Rows:", df.shape[0])
    print("Final Columns:", df.shape[1])

    print("\n4. ATTRITION DISTRIBUTION")
    print("-" * 45)

    print(df["attrition"].value_counts())

    print("\n5. OUTPUT FILE")
    print("-" * 45)

    print(OUTPUT_FILE)

    print("\n" + "=" * 65)
    print("          DATA CLEANING COMPLETED")
    print("=" * 65)


# ==========================================
# 3. EXECUTION
# ==========================================

if __name__ == "__main__":
    clean_data()
