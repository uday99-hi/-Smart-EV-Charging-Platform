import subprocess
import sys


stations = [
    "EVCS-001",
    "EVCS-002",
    "EVCS-003",
    "EVCS-004",
    "EVCS-005"
]


processes = []

print("Starting all EV charging station simulators...")
print("---------------------------------------------")

for station in stations:

    print(f"Starting {station}...")

    process = subprocess.Popen(
        [
            sys.executable,
            "simulator/charging_station.py",
            station
        ]
    )

    processes.append(process)


print("---------------------------------------------")
print("All charging stations are running.")
print("Press Ctrl+C to stop all simulators.")


try:

    for process in processes:
        process.wait()

except KeyboardInterrupt:

    print("\nStopping all charging stations...")

    for process in processes:
        process.terminate()

    print("All simulators stopped.")