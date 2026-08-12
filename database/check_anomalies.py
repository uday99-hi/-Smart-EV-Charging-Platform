from database.connection import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
    SELECT anomaly_status, COUNT(*)
    FROM charging_data
    GROUP BY anomaly_status
    ORDER BY anomaly_status;
""")

results = cursor.fetchall()

print("Anomaly Summary")
print("----------------")
for status, count in results:
    print(status, ":", count)

cursor.close()
conn.close()