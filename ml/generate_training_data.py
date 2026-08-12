import random
from datetime import datetime, timedelta

from database.connection import get_connection


TOTAL_RECORDS = 500
ANOMALY_COUNT = 25
STATION_COUNT = 5


def generate_data():
    conn = get_connection()
    cursor = conn.cursor()

    # Generate data over the last 30 days
    start_time = datetime.now() - timedelta(days=30)

    for i in range(TOTAL_RECORDS):

        # Spread records across time
        created_at = start_time + timedelta(
            minutes=i * 87 + random.randint(0, 30)
        )

        # Assign a station
        station_id = f"EVCS-{random.randint(1, STATION_COUNT):03d}"

        # Decide whether this record is abnormal
        is_anomaly = i < ANOMALY_COUNT

        if is_anomaly:
            # Abnormal charging conditions
            power = random.uniform(75, 100)
            battery_level = random.uniform(10, 90)
            temperature = random.uniform(45, 65)
            energy_delivered = random.uniform(50, 100)
            anomaly_status = "ANOMALY"

        else:
            # Normal charging conditions
            power = random.uniform(20, 60)
            battery_level = random.uniform(20, 95)
            temperature = random.uniform(25, 35)
            energy_delivered = random.uniform(1, 40)
            anomaly_status = "NORMAL"

        cursor.execute(
            """
            INSERT INTO charging_data
            (
                station_id,
                status,
                power,
                battery_level,
                temperature,
                energy_delivered,
                created_at,
                anomaly_status
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """,
            (
                station_id,
                "CHARGING",
                round(power, 2),
                round(battery_level, 2),
                round(temperature, 2),
                round(energy_delivered, 3),
                created_at,
                anomaly_status
            )
        )

    conn.commit()

    cursor.close()
    conn.close()

    print("Training data generated successfully!")
    print("Records added:", TOTAL_RECORDS)
    print("Normal records:", TOTAL_RECORDS - ANOMALY_COUNT)
    print("Abnormal records:", ANOMALY_COUNT)


if __name__ == "__main__":
    generate_data()