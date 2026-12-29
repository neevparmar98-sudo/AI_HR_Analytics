
from pathlib import Path

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    classification_report,
    confusion_matrix,
    average_precision_score,
    balanced_accuracy_score
)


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
# LOAD AND PREPARE DATA
# ============================================================

def train_models():

    print("=" * 60)
    print("HR ANALYTICS - MACHINE LEARNING MODEL TRAINING")
    print("=" * 60)

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH)

    # Validate required columns
    required_columns = ["attrition", "employeenumber"]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Target variable
    y = df["attrition"].map({
        "Yes": 1,
        "No": 0
    })

    if y.isna().any():
        raise ValueError("Invalid attrition target values.")

    # Feature variables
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

    print(f"\nTotal employees: {len(df)}")
    print(f"Total features: {X.shape[1]}")
    print(f"Numerical features: {len(numerical_features)}")
    print(f"Categorical features: {len(categorical_features)}")

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    print(f"\nTraining records: {len(X_train)}")
    print(f"Testing records: {len(X_test)}")


    # ========================================================
    # PREPROCESSING PIPELINE
    # ========================================================

    numerical_transformer = Pipeline(
        steps=[
            ("scaler", StandardScaler())
        ]
    )

    categorical_transformer = Pipeline(
        steps=[
            (
                "onehot",
                OneHotEncoder(handle_unknown="ignore")
            )
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numerical_transformer, numerical_features),
            ("cat", categorical_transformer, categorical_features)
        ]
    )


    # ========================================================
    # DEFINE MACHINE LEARNING MODELS
    # ========================================================

    models = {

        "Logistic Regression": LogisticRegression(
            class_weight="balanced",
            max_iter=1000,
            random_state=42
        ),

        "Random Forest": RandomForestClassifier(
            n_estimators=300,
            class_weight="balanced",
            random_state=42,
            n_jobs=-1
        )

    }


    # ========================================================
    # TRAIN AND EVALUATE MODELS
    # ========================================================

    results = []

    for model_name, model in models.items():

        print("\n" + "=" * 60)
        print(f"TRAINING: {model_name}")
        print("=" * 60)

        pipeline = Pipeline(
            steps=[
                ("preprocessor", preprocessor),
                ("classifier", model)
            ]
        )

        # Train model
        pipeline.fit(X_train, y_train)

        # Predictions
        y_pred = pipeline.predict(X_test)

        y_probability = pipeline.predict_proba(X_test)[:, 1]

        # Basic evaluation metrics
        accuracy = accuracy_score(y_test, y_pred)

        precision = precision_score(
            y_test,
            y_pred,
            zero_division=0
        )

        recall = recall_score(
            y_test,
            y_pred,
            zero_division=0
        )

        f1 = f1_score(
            y_test,
            y_pred,
            zero_division=0
        )

        roc_auc = roc_auc_score(
            y_test,
            y_probability
        )

        # Additional evaluation metrics
        pr_auc = average_precision_score(
            y_test,
            y_probability
        )

        balanced_acc = balanced_accuracy_score(
            y_test,
            y_pred
        )

        cm = confusion_matrix(y_test, y_pred)

        # Display metrics
        print(f"\nAccuracy:            {accuracy:.4f}")
        print(f"Precision:           {precision:.4f}")
        print(f"Recall:              {recall:.4f}")
        print(f"F1 Score:            {f1:.4f}")
        print(f"ROC-AUC:             {roc_auc:.4f}")
        print(f"PR-AUC:              {pr_auc:.4f}")
        print(f"Balanced Accuracy:   {balanced_acc:.4f}")

        print("\nConfusion Matrix:")
        print(cm)

        print("\nClassification Report:")

        print(
            classification_report(
                y_test,
                y_pred,
                labels=[0, 1],
                target_names=["Stayed", "Left"],
                zero_division=0
            )
        )

        # Store results
        results.append({
            "Model": model_name,
            "Accuracy": accuracy,
            "Precision": precision,
            "Recall": recall,
            "F1 Score": f1,
            "ROC-AUC": roc_auc,
            "PR-AUC": pr_auc,
            "Balanced Accuracy": balanced_acc
        })


    # ========================================================
    # MODEL COMPARISON
    # ========================================================

    results_df = pd.DataFrame(results)

    print("\n" + "=" * 60)
    print("MODEL COMPARISON")
    print("=" * 60)

    print(
        results_df.to_string(
            index=False,
            formatters={
                "Accuracy": "{:.4f}".format,
                "Precision": "{:.4f}".format,
                "Recall": "{:.4f}".format,
                "F1 Score": "{:.4f}".format,
                "ROC-AUC": "{:.4f}".format,
                "PR-AUC": "{:.4f}".format,
                "Balanced Accuracy": "{:.4f}".format
            }
        )
    )

    print("\nMODEL TRAINING COMPLETED SUCCESSFULLY")
    print("=" * 60)


# ============================================================
# MAIN EXECUTION
# ============================================================

if __name__ == "__main__":
    train_models()
