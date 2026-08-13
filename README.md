# Smart EV Charging Intelligence Platform

A real-time EV charging monitoring and anomaly detection platform built using Python, FastAPI, PostgreSQL, Machine Learning, and Power BI.

The project simulates multiple EV charging stations, collects charging telemetry, stores the data in PostgreSQL, detects abnormal charging behavior using Machine Learning, and presents analytical insights through a Power BI dashboard.

## Project Overview

The Smart EV Charging Intelligence Platform is designed to monitor EV charging stations and identify unusual charging behavior.

The system collects:

- Station ID
- Charging status
- Charging power
- Battery level
- Temperature
- Energy delivered
- Timestamp

The data flows through the following pipeline:

```text
EV Charging Station Simulator
            ↓
       FastAPI Backend
            ↓
        PostgreSQL
            ↓
    Anomaly Detection
            ↓
        Power BI


Key Features

Real-time EV charging data simulation
Multiple charging station simulation
FastAPI REST API
PostgreSQL data storage
Charging session tracking
Machine Learning anomaly detection
Normal vs anomaly classification
Station-level anomaly analysis
Power BI analytical dashboard
Git/GitHub version control


--Technologies Used-

Programming

-Python


-Backend
-FastAPI
-Uvicorn
-Pydantic


Database

-PostgreSQL
-psycopg2


Machine Learning

-Pandas
-Scikit-learn
-Isolation Forest


Data Simulation

-Python
-Requests
-Random


Visualization

-Microsoft Power BI


Development Tools

-VS Code
-Git
-GitHub

Smart-EV-Charging-Platform/
│
├── backend/
│   └── main.py
│
├── database/
│   ├── connection.py
│   └── check_anomalies.py
│
├── ml/
│   ├── anomaly_detection.py
│   ├── evaluate_model.py
│   ├── analyze_anomalies.py
│   └── generate_training_data.py
│
├── simulator/
│   ├── charging_station.py
│   └── run_all_stations.py
│
├── .gitignore
└── README.md


EV Charging Simulation

The project simulates five EV charging stations:
EVCS-001
EVCS-002
EVCS-003
EVCS-004
EVCS-005

Each station generates changing telemetry values including:

Charging power
Battery percentage
Temperature
Energy delivered
Charging status

Today 1:18 PM
Yes
Next

Perfect. Let's now fill the README completely.

Open your README.md, delete anything currently inside it, and paste this:

# Smart EV Charging Intelligence Platform

A real-time EV charging monitoring and anomaly detection platform built using Python, FastAPI, PostgreSQL, Machine Learning, and Power BI.

The project simulates multiple EV charging stations, collects charging telemetry, stores the data in PostgreSQL, detects abnormal charging behavior using Machine Learning, and presents analytical insights through a Power BI dashboard.

## Project Overview

The Smart EV Charging Intelligence Platform is designed to monitor EV charging stations and identify unusual charging behavior.

The system collects:

- Station ID
- Charging status
- Charging power
- Battery level
- Temperature
- Energy delivered
- Timestamp

The data flows through the following pipeline:

```text
EV Charging Station Simulator
            ↓
       FastAPI Backend
            ↓
        PostgreSQL
            ↓
    Anomaly Detection
            ↓
        Power BI
Key Features
Real-time EV charging data simulation
Multiple charging station simulation
FastAPI REST API
PostgreSQL data storage
Charging session tracking
Machine Learning anomaly detection
Normal vs anomaly classification
Station-level anomaly analysis
Power BI analytical dashboard
Git/GitHub version control
Technologies Used
Programming
Python
Backend
FastAPI
Uvicorn
Pydantic
Database
PostgreSQL
psycopg2
Machine Learning
Pandas
Scikit-learn
Isolation Forest
Data Simulation
Python
Requests
Random
Visualization
Microsoft Power BI
Development Tools
VS Code
Git
GitHub
Project Structure
Smart-EV-Charging-Platform/
│
├── backend/
│   └── main.py
│
├── database/
│   ├── connection.py
│   └── check_anomalies.py
│
├── ml/
│   ├── anomaly_detection.py
│   ├── evaluate_model.py
│   ├── analyze_anomalies.py
│   └── generate_training_data.py
│
├── simulator/
│   ├── charging_station.py
│   └── run_all_stations.py
│
├── .gitignore
└── README.md
EV Charging Simulation

The project simulates five EV charging stations:

EVCS-001
EVCS-002
EVCS-003
EVCS-004
EVCS-005

Each station generates changing telemetry values including:

Charging power
Battery percentage
Temperature
Energy delivered
Charging status

The simulator sends the generated telemetry to the FastAPI backend using HTTP POST requests

FastAPI Backend

The FastAPI backend receives charging telemetry through: POST /charging-data
The backend validates the incoming data using Pydantic and stores it in PostgreSQL.



PostgreSQL Database

PostgreSQL is used to store charging telemetry and charging session information.

The main charging data includes: 
station_id
status
power
battery_level
temperature
energy_delivered
created_at
anomaly_status

---Machine Learning Anomaly Detection---

The project uses the Isolation Forest algorithm to identify unusual charging behavior.

The model uses four main features:
Power
Battery Level
Temperature
Energy Delivered


Data Analysis Insights

Analysis of the labeled charging records revealed significant differences between normal and anomalous charging behavior.

Average Charging Power
Average Energy Delivered
Temperature
Anomalies by Station


---Power BI Dashboard---

The Power BI dashboard provides analytical insights into charging station performance and abnormal charging behavior.

The dashboard includes:

Station-level charging analysis
Normal vs anomaly distribution
Average charging power
Charging power over time
Battery level over time
Temperature over time
Energy delivered over time
Normal vs anomaly by station
Average charging power by station
Average battery level by station
Energy delivered by station

The dashboard is designed to help identify unusual charging behavior and compare the performance of different charging stations.

---How to Run the Project---

1. Clone the Repository
git clone https://github.com/uday99-hi/-Smart-EV-Charging-Platform.git
cd -Smart-EV-Charging-Platform

2. Create Virtual Environment
python -m venv venv

3. Activate Virtual Environment
.\venv\Scripts\Activate.ps1

4. Install Dependencies
python -m pip install fastapi uvicorn pandas scikit-learn psycopg2-binary requests

5. Configure PostgreSQL
Make sure PostgreSQL is running and configure the database connection in:
database/connection.py
Do not commit database passwords or other sensitive credentials to GitHub.

6. Start FastAPI
From the project root:
python -m uvicorn backend.main:app --reload
The API will run locally on:
http://127.0.0.1:8000

7. Run the Charging Simulator
For one station:
python simulator/charging_station.py EVCS-001
To simulate all stations:
python simulator/run_all_stations.py

8. Run Machine Learning Anomaly Detection
python -m ml.anomaly_detection

9. Evaluate the ML Model
python -m ml.evaluate_model

10. Analyze Anomalies
python -m ml.analyze_anomalies


---Future Improvements---
Real-world EV charging datasets
Real-time ML-based anomaly prediction
Automated anomaly alerts
Predictive maintenance
Cloud deployment
API authentication
More charging stations
Advanced machine learning models
Historical charging session analytics
Automated Power BI data refresh


---Project Goal---

The goal of this project is to demonstrate how real-time EV charging data can be collected, stored, analyzed using Machine Learning, and transformed into actionable insights through data visualization.

The project combines backend development, database management, machine learning, data analysis, and business intelligence into a single end-to-end data platform.