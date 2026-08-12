import pandas as pd
from sklearn.ensemble import IsolationForest
from database.connection import get_connection


# Connect to PostgreSQL
conn = get_connection()

query = """
SELECT
    id,
    station_id,
    power,
    battery_level,
    temperature,
    energy_delivered
FROM charging_data
"""

df = pd.read_sql(query, conn)


# Check if data exists
if df.empty:
    print("No charging data found.")
    conn.close()
    exit()


print("Charging records loaded:", len(df))


# Features used by the ML model
features = [
    "power",
    "battery_level",
    "temperature",
    "energy_delivered"
]

X = df[features]


# Create Isolation Forest model
model = IsolationForest(
    contamination=0.1,
    random_state=42
)


# Train the model
model.fit(X)


# Predict anomalies
df["anomaly_prediction"] = model.predict(X)


# Convert predictions into readable labels
df["anomaly_status"] = df["anomaly_prediction"].map({
    1: "Normal",
    -1: "Anomaly"
})


# Save results back to PostgreSQL
cursor = conn.cursor()

for _, row in df.iterrows():

    cursor.execute(
        """
        UPDATE charging_data
        SET anomaly_status = %s
        WHERE id = %s
        """,
        (
            row["anomaly_status"],
            int(row["id"])
        )
    )


conn.commit()

cursor.close()
conn.close()


# Display results
print("\nAnomaly Detection Results")
print("-------------------------")

print(
    df[
        [
            "station_id",
            "power",
            "battery_level",
            "temperature",
            "energy_delivered",
            "anomaly_status"
        ]
    ].to_string(index=False)
)


# Display summary
anomaly_count = (df["anomaly_status"] == "Anomaly").sum()
normal_count = (df["anomaly_status"] == "Normal").sum()

print("\nTotal records:", len(df))
print("Normal records:", normal_count)
print("Anomalies detected:", anomaly_count)

print("\nML results saved to PostgreSQL successfully!")