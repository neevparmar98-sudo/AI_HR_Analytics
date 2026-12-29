
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    precision_score,
    recall_score,
    f1_score,
    balanced_accuracy_score,
    confusion_matrix
)

print("=" * 60)
print("HR ANALYTICS - THRESHOLD EVALUATION")
print("=" * 60)

# Load dataset
df = pd.read_csv("data/processed/employee_attrition_cleaned.csv")

# Prepare features and target
y = df["attrition"].map({"Yes": 1, "No": 0})
X = df.drop(columns=["attrition", "employeenumber"])

# Split off the final test set first
X_train_full, X_test, y_train_full, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Split remaining training data into training and validation
X_train, X_val, y_train, y_val = train_test_split(
    X_train_full,
    y_train_full,
    test_size=0.25,
    random_state=42,
    stratify=y_train_full
)

print(f"\nTraining records:   {len(X_train)}")
print(f"Validation records: {len(X_val)}")
print(f"Test records:       {len(X_test)}")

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

# Logistic Regression pipeline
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

# Train using training data only
model.fit(X_train, y_train)

# Get validation probabilities
y_prob = model.predict_proba(X_val)[:, 1]

# Evaluate different thresholds
thresholds = [0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60]

print("\n" + "=" * 60)
print("VALIDATION THRESHOLD COMPARISON")
print("=" * 60)

print(
    f"{'Threshold':<12}"
    f"{'Precision':<12}"
    f"{'Recall':<12}"
    f"{'F1 Score':<12}"
    f"{'Balanced Acc.':<15}"
)

for threshold in thresholds:

    y_pred = (y_prob >= threshold).astype(int)

    precision = precision_score(
        y_val, y_pred, zero_division=0
    )

    recall = recall_score(
        y_val, y_pred, zero_division=0
    )

    f1 = f1_score(
        y_val, y_pred, zero_division=0
    )

    balanced_acc = balanced_accuracy_score(
        y_val, y_pred
    )

    print(
        f"{threshold:<12.2f}"
        f"{precision:<12.4f}"
        f"{recall:<12.4f}"
        f"{f1:<12.4f}"
        f"{balanced_acc:<15.4f}"
    )

print("\nTHRESHOLD EVALUATION COMPLETED")
print("=" * 60)
