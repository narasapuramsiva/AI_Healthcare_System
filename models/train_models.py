import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

# Create models folder
os.makedirs("models", exist_ok=True)

# ==========================
# Disease Prediction Model
# ==========================

diabetes_data = {
    "Age": [25, 35, 45, 55, 65, 30, 40, 50],
    "Glucose": [80, 95, 140, 160, 180, 90, 120, 170],
    "BMI": [22, 25, 28, 31, 35, 24, 29, 33],
    "Outcome": [0, 0, 1, 1, 1, 0, 0, 1]
}

df = pd.DataFrame(diabetes_data)

X = df[["Age", "Glucose", "BMI"]]
y = df["Outcome"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

disease_model = RandomForestClassifier()
disease_model.fit(X_train, y_train)

joblib.dump(disease_model, "models/disease_model.pkl")

# ==========================
# Patient Outcome Model
# ==========================

outcome_data = {
    "Age": [25, 35, 45, 55, 65, 30, 40, 50],
    "Severity": [1, 2, 3, 4, 5, 2, 3, 4],
    "RecoveryDays": [5, 7, 10, 15, 20, 6, 9, 14]
}

df2 = pd.DataFrame(outcome_data)

X2 = df2[["Age", "Severity"]]
y2 = df2["RecoveryDays"]

outcome_model = RandomForestRegressor()
outcome_model.fit(X2, y2)

joblib.dump(outcome_model, "models/outcome_model.pkl")

# ==========================
# Resource Prediction Model
# ==========================

resource_data = {
    "Patients": [50, 60, 70, 80, 90, 100, 110, 120],
    "BedsNeeded": [20, 25, 30, 35, 40, 45, 50, 55]
}

df3 = pd.DataFrame(resource_data)

X3 = df3[["Patients"]]
y3 = df3["BedsNeeded"]

resource_model = RandomForestRegressor()
resource_model.fit(X3, y3)

joblib.dump(resource_model, "models/resource_model.pkl")

print("All models saved successfully!")