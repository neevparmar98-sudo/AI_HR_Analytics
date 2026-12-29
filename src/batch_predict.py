
import os
import joblib
import pandas as pd

print("=" * 65)
print("HR ANALYTICS - BATCH EMPLOYEE ATTRITION PREDICTION")
print("=" * 65)

# Load saved model
saved_model = joblib.load("models/hr_attrition_model.joblib")

model = saved_model["model"]
threshold = saved_model["threshold"]

# Load cleaned employee data
df = pd.read_csv(
    "data/processed/employee_attrition_cleaned.csv"
)

# Keep employee identifiers for the output
employee_ids = df["employeenumber"]

# Prepare prediction features
X = df.drop(
    columns=["attrition", "employeenumber"]
)

# Predict attrition probabilities
probabilities = model.predict_proba(X)[:, 1]

# Apply selected threshold
predictions = (probabilities >= threshold).astype(int)

# Create results dataframe
results = pd.DataFrame({
    "EmployeeNumber": employee_ids,
    "AttritionProbability": (probabilities * 100).round(2),
    "PredictedAttrition": [
        "Higher Estimated Risk" if value == 1
        else "Lower Estimated Risk"
        for value in predictions
    ]
})

# Sort by estimated risk probability
results = results.sort_values(
    by="AttritionProbability",
    ascending=False
)

# Save results
os.makedirs("reports", exist_ok=True)

output_path = "reports/batch_attrition_predictions.csv"

results.to_csv(output_path, index=False)

# Display summary
print(f"\nTotal Employees Analysed: {len(results)}")

print(
    f"Higher Estimated Risk: "
    f"{(predictions == 1).sum()}"
)

print(
    f"Lower Estimated Risk: "
    f"{(predictions == 0).sum()}"
)

print("\nTop 10 Employees by Estimated Attrition Probability:")

print(results.head(10).to_string(index=False))

print("\nReport saved successfully!")
print(f"Location: {output_path}")

print("\nBATCH PREDICTION COMPLETED")
print("=" * 65)
