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
    print("No labeled charging data found.")
    exit()

print("Total labeled records:", len(df))


# ==============================
# Overall Power Statistics
# ==============================

average_power = df["power"].mean()
maximum_power = df["power"].max()
minimum_power = df["power"].min()


print("\nOverall Power Statistics")
print("--------------------------------")
print(f"Minimum power : {minimum_power:.2f} kW")
print(f"Maximum power : {maximum_power:.2f} kW")
print(f"Average power : {average_power:.2f} kW")


# ==============================
# Compare Normal vs Anomaly
# ==============================

power_comparison = (
    df.groupby("anomaly_status")["power"]
    .agg(["count", "mean", "min", "max"])
    .round(2)
)


print("\nPower Comparison")
print("--------------------------------")
print(power_comparison)


# ==============================
# Identify High-Power Records
# ==============================

high_power_threshold = 80

high_power = df[df["power"] >= high_power_threshold]


print("\nHigh-Power Records")
print("--------------------------------")
print(
    f"Records with power >= {high_power_threshold} kW:",
    len(high_power)
)


# ==============================
# High-Power Anomaly Analysis
# ==============================

if not high_power.empty:

    high_power_status = (
        high_power["anomaly_status"]
        .value_counts()
    )

    print("\nHigh-Power Records by Status")
    print("--------------------------------")
    print(high_power_status)


# ==============================
# Station-wise High Power Analysis
# ==============================

station_power = (
    high_power.groupby("station_id")
    .agg(
        high_power_records=("power", "count"),
        average_power=("power", "mean"),
        maximum_power=("power", "max")
    )
    .sort_values(
        "high_power_records",
        ascending=False
    )
)


print("\nHigh-Power Records by Station")
print("--------------------------------")

if station_power.empty:
    print("No stations exceeded the threshold.")
else:
    print(station_power.round(2))


print("\nAbnormal power analysis completed successfully!")