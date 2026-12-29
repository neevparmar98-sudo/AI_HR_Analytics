
import joblib
import pandas as pd

print("=" * 60)
print("HR ANALYTICS - EMPLOYEE ATTRITION PREDICTION")
print("=" * 60)

# Load saved model
saved_model = joblib.load("models/hr_attrition_model.joblib")

model = saved_model["model"]
threshold = saved_model["threshold"]

print(f"\nModel loaded successfully!")
print(f"Prediction threshold: {threshold}")

# Load a sample employee record for demonstration
df = pd.read_csv(
    "data/processed/employee_attrition_cleaned.csv"
)

# Select one employee record
employee = df.drop(
    columns=["attrition", "employeenumber"]
).iloc[[0]]

# Predict attrition probability
probability = model.predict_proba(employee)[0][1]

# Apply selected threshold
prediction = int(probability >= threshold)

print("\n" + "=" * 60)
print("PREDICTION RESULT")
print("=" * 60)

print(f"\nAttrition Probability: {probability * 100:.2f}%")

if prediction == 1:
    print("Prediction: Higher estimated attrition risk")
else:
    print("Prediction: Lower estimated attrition risk")

print("\nEmployee Details:")
print(f"Age: {employee.iloc[0]['age']}")
print(f"Department: {employee.iloc[0]['department']}")
print(f"Job Role: {employee.iloc[0]['jobrole']}")
print(f"Monthly Income: {employee.iloc[0]['monthlyincome']}")
print(f"Overtime: {employee.iloc[0]['overtime']}")
print(f"Years at Company: {employee.iloc[0]['yearsatcompany']}")

print("\nPREDICTION COMPLETED")
print("=" * 60)
