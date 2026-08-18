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
    created_at
FROM charging_data
WHERE power IS NOT NULL
  AND created_at IS NOT NULL
ORDER BY created_at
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

print("\nFirst 10 records")
print("----------------")
print(df.head(10).to_string(index=False))


print("\nLast 10 records")
print("----------------")
print(df.tail(10).to_string(index=False))


# ==============================
# Time range
# ==============================

print("\nTime Range")
print("----------------")

print("Start:", df["created_at"].min())
print("End:", df["created_at"].max())


# ==============================
# Stations
# ==============================

print("\nStations")
print("----------------")

print(df["station_id"].unique())


# ==============================
# Records by station
# ==============================

print("\nRecords by Station")
print("----------------")

print(
    df["station_id"]
    .value_counts()
    .sort_index()
)


# ==============================
# Power statistics
# ==============================

print("\nPower Statistics")
print("----------------")

print(df["power"].describe().round(2))


print("\nDemand data analysis completed successfully!")