from fastapi import FastAPI
from pydantic import BaseModel
from database.connection import get_connection
from datetime import datetime


app = FastAPI(
    title="Smart EV Charging Platform",
    description="Real-time EV charging monitoring backend",
    version="1.0.0"
)


# ==============================
# Charging Data Model
# ==============================

class ChargingData(BaseModel):
    station_id: str
    status: str
    power: float
    battery_level: float
    temperature: float
    energy_delivered: float


# ==============================
# Home Route
# ==============================

@app.get("/")
def home():

    return {
        "message": "Smart EV Charging Platform is running!"
    }


# ==============================
# Real-Time Charging Data
# ==============================

@app.post("/charging-data")
def receive_charging_data(data: ChargingData):

    conn = get_connection()
    cursor = conn.cursor()


    # ==============================
    # Real-Time Anomaly Detection
    # ==============================

    if (
        data.power > 75
        or data.temperature > 45
        or data.battery_level < 0
        or data.battery_level > 100
    ):

        anomaly_status = "ANOMALY"

    else:

        anomaly_status = "NORMAL"


    # ==============================
    # Store Charging Telemetry
    # ==============================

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
            anomaly_status
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """,
        (
            data.station_id,
            data.status,
            data.power,
            data.battery_level,
            data.temperature,
            data.energy_delivered,
            anomaly_status
        )
    )


    # ==============================
    # Create Charging Session
    # ==============================

    if data.status == "CHARGING":

        cursor.execute(
            """
            SELECT session_id
            FROM charging_sessions
            WHERE station_id = %s
            AND status = 'CHARGING'
            ORDER BY session_id DESC
            LIMIT 1
            """,
            (data.station_id,)
        )

        active_session = cursor.fetchone()


        # Create a session only if one is not already active
        if active_session is None:

            cursor.execute(
                """
                INSERT INTO charging_sessions
                (
                    station_id,
                    status,
                    start_time,
                    energy_delivered
                )
                VALUES (%s, %s, %s, %s)
                """,
                (
                    data.station_id,
                    "CHARGING",
                    datetime.now(),
                    data.energy_delivered
                )
            )


    # ==============================
    # Complete Charging Session
    # ==============================

    if data.status == "COMPLETED":

        cursor.execute(
            """
            UPDATE charging_sessions
            SET
                status = 'COMPLETED',
                end_time = %s,
                energy_delivered = %s
            WHERE session_id = (
                SELECT session_id
                FROM charging_sessions
                WHERE station_id = %s
                AND status = 'CHARGING'
                ORDER BY session_id DESC
                LIMIT 1
            )
            """,
            (
                datetime.now(),
                data.energy_delivered,
                data.station_id
            )
        )


    # ==============================
    # Save Changes
    # ==============================

    conn.commit()

    cursor.close()
    conn.close()


    # ==============================
    # API Response
    # ==============================

    return {
        "message": "Charging data stored successfully",
        "station_id": data.station_id,
        "status": data.status,
        "anomaly_status": anomaly_status,
        "power": data.power,
        "battery_level": data.battery_level,
        "temperature": data.temperature,
        "energy_delivered": data.energy_delivered
    }