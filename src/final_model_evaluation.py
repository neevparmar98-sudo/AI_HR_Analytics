
import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    average_precision_score,
    balanced_accuracy_score,
    confusion_matrix,
    classification_report
)

print("=" * 65)
print("HR ANALYTICS - FINAL MODEL EVALUATION")
print("=" * 65)

# Selected using validation data
SELECTED_THRESHOLD = 0.60

# Load dataset
df = pd.read_csv(
    "data/processed/employee_attrition_cleaned.csv"
)

# Prepare target and features
y = df["attrition"].map({"Yes": 1, "No": 0})
X = df.drop(columns=["attrition", "employeenumber"])

# Create final training and untouched test sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print(f"\nTraining records: {len(X_train)}")
print(f"Testing records:  {len(X_test)}")
print(f"Selected threshold: {SELECTED_THRESHOLD}")

# Identify feature types
numerical_features = X_train.select_dtypes(
    include=["int64", "float64"]
).columns.tolist()

categorical_features = X_train.select_dtypes(
    include=["object"]
).columns.tolist()

# Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), numerical_features),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features)
    ]
)

# Final Logistic Regression pipeline
model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("classifier", LogisticRegression(
            class_weight="balanced",
            max_iter=1000,
            random_state=42
        ))
    ]
)

# Train on all training data
model.fit(X_train, y_train)

# Predict probabilities on untouched test data
y_prob = model.predict_proba(X_test)[:, 1]

# Compare default and selected thresholds
for threshold in [0.50, SELECTED_THRESHOLD]:

    y_pred = (y_prob >= threshold).astype(int)

    print("\n" + "=" * 65)
    print(f"RESULTS AT THRESHOLD: {threshold:.2f}")
    print("=" * 65)

    print(f"Accuracy:            {accuracy_score(y_test, y_pred):.4f}")
    print(f"Precision:           {precision_score(y_test, y_pred, zero_division=0):.4f}")
    print(f"Recall:              {recall_score(y_test, y_pred, zero_division=0):.4f}")
    print(f"F1 Score:            {f1_score(y_test, y_pred, zero_division=0):.4f}")
    print(f"ROC-AUC:             {roc_auc_score(y_test, y_prob):.4f}")
    print(f"PR-AUC:              {average_precision_score(y_test, y_prob):.4f}")
    print(f"Balanced Accuracy:   {balanced_accuracy_score(y_test, y_pred):.4f}")

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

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

# Save final model and selected threshold
os.makedirs("models", exist_ok=True)

joblib.dump(
    {
        "model": model,
        "threshold": SELECTED_THRESHOLD
    },
    "models/hr_attrition_model.joblib"
)

print("\nFinal model saved successfully!")
print("Location: models/hr_attrition_model.joblib")

print("\nFINAL MODEL EVALUATION COMPLETED")
print("=" * 65)
