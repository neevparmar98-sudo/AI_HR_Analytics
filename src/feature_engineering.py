
from pathlib import Path

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline


# ============================================================
# PROJECT PATHS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "employee_attrition_cleaned.csv"
)


# ============================================================
# FEATURE PREPARATION AND PREPROCESSING
# ============================================================

def prepare_features():

    print("=" * 60)
    print("HR ANALYTICS - DATA PREPROCESSING")
    print("=" * 60)

    # Load dataset
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    df = pd.read_csv(DATA_PATH)

    print(f"\nDataset shape: {df.shape}")

    # Separate target
    y = df["attrition"].map({
        "Yes": 1,
        "No": 0
    })

    if y.isna().any():
        raise ValueError("Invalid values in attrition column.")

    # Remove target and employee identifier
    X = df.drop(
        columns=["attrition", "employeenumber"]
    )

    # Identify feature types
    numerical_features = X.select_dtypes(
        include=["int64", "float64"]
    ).columns.tolist()

    categorical_features = X.select_dtypes(
        include=["object"]
    ).columns.tolist()

    print("\nFEATURE COUNTS")
    print("-" * 40)
    print(f"Numerical: {len(numerical_features)}")
    print(f"Categorical: {len(categorical_features)}")

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    # Numerical preprocessing
    numerical_transformer = Pipeline(
        steps=[
            ("scaler", StandardScaler())
        ]
    )

    # Categorical preprocessing
    categorical_transformer = Pipeline(
        steps=[
            (
                "onehot",
                OneHotEncoder(handle_unknown="ignore")
            )
        ]
    )

    # Combine transformations
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numerical_transformer, numerical_features),
            ("cat", categorical_transformer, categorical_features)
        ]
    )

    # Fit only on training data
    X_train_processed = preprocessor.fit_transform(X_train)

    # Transform test data without fitting again
    X_test_processed = preprocessor.transform(X_test)

    # Results
    print("\nPREPROCESSING RESULTS")
    print("-" * 40)

    print(f"Training records: {X_train_processed.shape[0]}")
    print(f"Testing records: {X_test_processed.shape[0]}")

    print(f"Original feature count: {X.shape[1]}")
    print(f"Processed feature count: {X_train_processed.shape[1]}")

    print(f"Training matrix shape: {X_train_processed.shape}")
    print(f"Testing matrix shape: {X_test_processed.shape}")

    print("\nPREPROCESSING COMPLETED SUCCESSFULLY")
    print("=" * 60)


# ============================================================
# MAIN EXECUTION
# ============================================================

if __name__ == "__main__":
    prepare_features()
