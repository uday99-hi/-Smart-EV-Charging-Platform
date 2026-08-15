import pandas as pd
from database.connection import get_connection


# ==============================
# Connect to PostgreSQL
# ==============================

conn = get_connection()

query = """
SELECT
    station_id,
    status,
    power,
    energy_delivered,
    created_at
FROM charging_data
"""

df = pd.read_sql(query, conn)

conn.close()


# ==============================
# Check data
# ==============================

if df.empty:
    print("No charging data found.")
    exit()

print("Total records:", len(df))


# ==============================
# Station Utilization Analysis
# ==============================

station_analysis = df.groupby("station_id").agg(
    total_records=("station_id", "count"),
    total_energy=("energy_delivered", "sum"),
    average_power=("power", "mean"),
    charging_records=("status", lambda x: (x == "CHARGING").sum())
).reset_index()


# ==============================
# Calculate Utilization %
# ==============================

station_analysis["utilization_percentage"] = (
    station_analysis["charging_records"]
    / station_analysis["total_records"]
) * 100


# ==============================
# Round values
# ==============================

station_analysis["total_energy"] = (
    station_analysis["total_energy"].round(2)
)

station_analysis["average_power"] = (
    station_analysis["average_power"].round(2)
)

station_analysis["utilization_percentage"] = (
    station_analysis["utilization_percentage"].round(2)
)


# ==============================
# Sort by utilization
# ==============================

station_analysis = station_analysis.sort_values(
    "utilization_percentage",
    ascending=False
)


# ==============================
# Display results
# ==============================

print("\nStation Utilization Analysis")
print("--------------------------------")

print(station_analysis.to_string(index=False))


print("\nStation utilization analysis completed successfully!")