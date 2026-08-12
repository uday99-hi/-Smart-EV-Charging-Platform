import random
import time
import requests
import sys
from datetime import datetime


# ==============================
# Charging Station Configuration
# ==============================

# Get station ID from command line
if len(sys.argv) > 1:
    station_id = sys.argv[1]
else:
    station_id = "EVCS-001"

battery_level = random.uniform(20, 40)
energy_delivered = 0.0
temperature = random.uniform(25, 30)
power = random.uniform(35, 50)

status = "PREPARING"


# ==============================
# Simulator Startup
# ==============================

print("Smart EV Charging Station Simulator")
print("------------------------------------")
print("Station:", station_id)
print("Press Ctrl+C to stop the simulator.")
print()


# ==============================
# Main Simulator Loop
# ==============================

try:

    while True:

        # ------------------------------
        # Vehicle Preparing
        # ------------------------------

        if status == "PREPARING":

            print("Vehicle connected. Preparing to charge...")

            time.sleep(3)

            status = "CHARGING"


        # ------------------------------
        # Vehicle Charging
        # ------------------------------

        elif status == "CHARGING":

            # Simulate charging power changes
            power_change = random.uniform(-2, 2)
            power += power_change

            # Keep power between 20 and 60 kW
            power = max(20, min(power, 60))


            # Increase battery level
            battery_increase = random.uniform(0.3, 0.8)
            battery_level += battery_increase

            # Maximum battery level = 100%
            battery_level = min(battery_level, 100)


            # Calculate energy delivered
            energy_delivered += power * (2 / 3600)


            # Simulate temperature changes
            temperature_change = random.uniform(-0.2, 0.4)
            temperature += temperature_change


            # Generate timestamp
            timestamp = datetime.now()


            # ==============================
            # Prepare Telemetry Data
            # ==============================

            charging_data = {
                "station_id": station_id,
                "status": status,
                "power": round(power, 2),
                "battery_level": round(battery_level, 2),
                "temperature": round(temperature, 2),
                "energy_delivered": round(energy_delivered, 3)
            }


            # ==============================
            # Send Data to FastAPI
            # ==============================

            try:

                response = requests.post(
                    "http://127.0.0.1:8000/charging-data",
                    json=charging_data,
                    timeout=5
                )

                backend_status = response.status_code

            except requests.exceptions.RequestException:

                backend_status = None


            # ==============================
            # Display Telemetry
            # ==============================

            print("Timestamp:", timestamp)
            print("Station ID:", station_id)
            print("Status:", status)
            print("Power:", round(power, 2), "kW")
            print("Battery:", round(battery_level, 2), "%")
            print("Temperature:", round(temperature, 2), "°C")
            print(
                "Energy Delivered:",
                round(energy_delivered, 3),
                "kWh"
            )


            # Display backend status
            if backend_status == 200:

                print("Backend Response: 200")

            else:

                print("Backend unavailable. Data could not be sent.")


            print("-" * 40)


            # Check whether charging is complete
            if battery_level >= 100:

                status = "COMPLETED"


            # Wait before next reading
            time.sleep(2)


        # ------------------------------
        # Charging Completed
        # ------------------------------

        elif status == "COMPLETED":

            print("Charging completed!")
            print("Vehicle disconnected.")
            print("-" * 40)

            time.sleep(3)

            status = "AVAILABLE"


        # ------------------------------
        # Station Available
        # ------------------------------

        elif status == "AVAILABLE":

            print("Station is now available for another vehicle.")
            print("-" * 40)

            time.sleep(5)

            # Start a new charging session
            battery_level = random.uniform(20, 40)

            energy_delivered = 0.0

            temperature = random.uniform(25, 30)

            power = random.uniform(35, 50)

            status = "PREPARING"


# ==============================
# Stop Simulator
# ==============================

except KeyboardInterrupt:

    print("\nSimulator stopped.")