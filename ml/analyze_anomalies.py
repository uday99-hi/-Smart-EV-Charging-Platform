import pandas as pd
from database.connection import get_connection


# ==============================
# Connect to PostgreSQL
# ==============================

conn = get_connection()

query = """
SELECT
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
# Compare Normal vs Anomaly
# ==============================

comparison = df.groupby("anomaly_status")[
    [
        "power",
        "battery_level",
        "temperature",
        "energy_delivered"
    ]
].mean()


print("\nAverage Charging Characteristics")
print("--------------------------------")

print(comparison.round(2))


# ==============================
# Difference between groups
# ==============================

normal = comparison.loc["NORMAL"]
anomaly = comparison.loc["ANOMALY"]

difference = anomaly - normal


print("\nDifference: Anomaly - Normal")
print("----------------------------")

print(difference.round(2))


# ==============================
# Anomaly count by station
# ==============================

station_anomalies = (
    df[df["anomaly_status"] == "ANOMALY"]
    .groupby("station_id")
    .size()
    .sort_values(ascending=False)
)


print("\nAnomalies by Station")
print("--------------------")

print(station_anomalies)


print("\nAnomaly analysis completed successfully!")