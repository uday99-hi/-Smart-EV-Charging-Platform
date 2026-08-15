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

print("Total labeled records:", len(df))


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


print("\nFault Pattern Comparison")
print("--------------------------------")
print(comparison.round(2))


# ==============================
# Calculate differences
# ==============================

normal = comparison.loc["Normal"]
anomaly = comparison.loc["Anomaly"]

difference = anomaly - normal


print("\nDifference: Anomaly - Normal")
print("--------------------------------")
print(difference.round(2))


# ==============================
# Station anomaly patterns
# ==============================

station_patterns = (
    df[df["anomaly_status"] == "Anomaly"]
    .groupby("station_id")
    .agg(
        anomaly_count=("station_id", "count"),
        average_power=("power", "mean"),
        average_temperature=("temperature", "mean"),
        average_battery=("battery_level", "mean"),
        average_energy=("energy_delivered", "mean")
    )
    .sort_values(
        "anomaly_count",
        ascending=False
    )
)


print("\nFault Patterns by Station")
print("--------------------------------")
print(station_patterns.round(2))


print("\nFault pattern analysis completed successfully!")