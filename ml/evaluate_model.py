import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
from database.connection import get_connection


# ==============================
# Connect to PostgreSQL
# ==============================

conn = get_connection()

query = """
SELECT
    id,
    station_id,
    power,
    battery_level,
    temperature,
    energy_delivered,
    anomaly_status
FROM charging_data
WHERE anomaly_status IS NOT NULL
"""

df = pd.read_sql(query, conn)

conn.close()


# ==============================
# Check data
# ==============================

if df.empty:
    print("No labeled data found.")
    exit()

print("Labeled records:", len(df))


# ==============================
# ML Features
# ==============================

features = [
    "power",
    "battery_level",
    "temperature",
    "energy_delivered"
]

X = df[features]

y = df["anomaly_status"].map({
    "NORMAL": 1,
    "ANOMALY": -1
})


# ==============================
# Split data
# ==============================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))


# ==============================
# Create Isolation Forest
# ==============================

model = IsolationForest(
    contamination=0.05,
    random_state=42
)


# ==============================
# Train only on training data
# ==============================

model.fit(X_train)


# ==============================
# Predict unseen test data
# ==============================

y_pred = model.predict(X_test)


# ==============================
# Confusion Matrix
# ==============================

print("\nConfusion Matrix")
print("----------------")

print(
    confusion_matrix(
        y_test,
        y_pred,
        labels=[1, -1]
    )
)


# ==============================
# Classification Report
# ==============================

print("\nClassification Report")
print("---------------------")

print(
    classification_report(
        y_test,
        y_pred,
        labels=[1, -1],
        target_names=["NORMAL", "ANOMALY"],
        zero_division=0
    )
)


# ==============================
# Prediction Summary
# ==============================

print("\nPrediction Summary")
print("------------------")

print(
    "Actual normal:",
    (y_test == 1).sum()
)

print(
    "Actual anomalies:",
    (y_test == -1).sum()
)

print(
    "Predicted normal:",
    (y_pred == 1).sum()
)

print(
    "Predicted anomalies:",
    (y_pred == -1).sum()
)

print("\nModel evaluation completed successfully!")