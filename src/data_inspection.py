
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Dataset location
DATA_FILE = BASE_DIR / "data" / "raw" / "employee_attrition.csv"


def inspect_data():

    print("=" * 65)
    print("       HR ANALYTICS - DATASET INSPECTION")
    print("=" * 65)

    # Load dataset
    df = pd.read_csv(DATA_FILE)

    # Dataset dimensions
    print("\n1. DATASET INFORMATION")
    print("-" * 45)

    print("Total Rows:", df.shape[0])
    print("Total Columns:", df.shape[1])

    # Column information
    print("\n2. COLUMN NAMES")
    print("-" * 45)

    for column in df.columns:
        print(column)

    # Data types
    print("\n3. DATA TYPES")
    print("-" * 45)

    print(df.dtypes)

    # Missing values
    print("\n4. MISSING VALUES")
    print("-" * 45)

    print(df.isnull().sum())

    print(
        "Total Missing Values:",
        df.isnull().sum().sum()
    )

    # Duplicate records
    print("\n5. DUPLICATE RECORDS")
    print("-" * 45)

    print("Duplicates:", df.duplicated().sum())

    # Attrition distribution
    print("\n6. ATTRITION DISTRIBUTION")
    print("-" * 45)

    print(df["Attrition"].value_counts())

    print("\nAttrition Percentage:")

    print(
        df["Attrition"]
        .value_counts(normalize=True)
        .mul(100)
        .round(2)
    )

    # Statistical summary
    print("\n7. STATISTICAL SUMMARY")
    print("-" * 45)

    print(df.describe())

    # Sample records
    print("\n8. FIRST 5 RECORDS")
    print("-" * 45)

    print(df.head())

    print("\n" + "=" * 65)
    print("       DATASET INSPECTION COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    inspect_data()
