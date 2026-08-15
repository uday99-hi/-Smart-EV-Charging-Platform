import pandas as pd
from database.connection import get_connection


# ==============================
# Connect to PostgreSQL
# ==============================

conn = get_connection()


# ==============================
# Read anomaly data
# ==============================

query = """
SELECT
    station_id,
    power,
    battery_level,
    temperature,
    energy_delivered,
    anomaly_status
FROM charging_data
WHERE anomaly_status = 'Anomaly'
"""

df = pd.read_sql(query, conn)


# ==============================
# Check data
# ==============================

if df.empty:
    print("No anomaly data found.")
    conn.close()
    exit()

print("Anomaly records:", len(df))


# ==============================
# Create station-level analysis
# ==============================

analysis = (
    df.groupby("station_id")
    .agg(
        anomaly_count=("station_id", "count"),
        average_power=("power", "mean"),
        average_temperature=("temperature", "mean"),
        average_battery=("battery_level", "mean"),
        average_energy=("energy_delivered", "mean")
    )
    .reset_index()
)


# ==============================
# Round values
# ==============================

analysis["average_power"] = analysis["average_power"].round(2)
analysis["average_temperature"] = analysis["average_temperature"].round(2)
analysis["average_battery"] = analysis["average_battery"].round(2)
analysis["average_energy"] = analysis["average_energy"].round(2)


# ==============================
# Save results to PostgreSQL
# ==============================
cursor = conn.cursor()

cursor.execute("TRUNCATE TABLE anomaly_analysis")

insert_query = """
INSERT INTO anomaly_analysis (
    station_id,
    anomaly_count,
    average_power,
    average_temperature,
    average_battery,
    average_energy
)
VALUES (
    %s, %s, %s, %s, %s, %s
)
"""

for _, row in analysis.iterrows():

    cursor.execute(
        insert_query,
        (
            row["station_id"],
            int(row["anomaly_count"]),
            float(row["average_power"]),
            float(row["average_temperature"]),
            float(row["average_battery"]),
            float(row["average_energy"])
        )
    )


conn.commit()
cursor.close()
conn.close()


# ==============================
# Display results
# ==============================

print("\nAnomaly Analysis Results")
print("--------------------------------")

print(analysis.to_string(index=False))

print("\nAnomaly analysis saved to PostgreSQL successfully!")