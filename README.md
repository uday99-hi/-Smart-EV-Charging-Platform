# Smart EV Charging Intelligence Platform

This project is an EV charging monitoring and anomaly detection system built using Python, FastAPI, PostgreSQL, Machine Learning and Power BI.

The project simulates data from multiple EV charging stations, sends the data to a FastAPI backend, stores it in PostgreSQL and uses Machine Learning to identify unusual charging behavior. The processed data is then visualized using Power BI.

## Project Overview

The main flow of the project is:

```text
EV Charging Simulator
        ↓
    FastAPI
        ↓
   PostgreSQL
        ↓
Machine Learning
        ↓
    Power BI


The system collects the following charging information:

Station ID
Charging status
Charging power
Battery level
Temperature
Energy delivered
Created timestamp
Anomaly status

Features
Simulates multiple EV charging stations
Sends charging data through a FastAPI API
Stores charging data in PostgreSQL
Detects abnormal charging records using Isolation Forest
Evaluates the Machine Learning model
Performs charging data analysis
Includes demand prediction
Power BI dashboard for visual analysis
Station-wise charging analysis



Technologies Used

Programming:
Python

Backend:
FastAPI
Uvicorn
Pydantic

Database:
PostgreSQL
psycopg2

Machine Learning / Data Analysis:
Pandas
Scikit-learn
Isolation Forest

Visualization:
Microsoft Power BI

Tools:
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
│   ├── generate_training_data.py
│   ├── demand_prediction.py
│   └── demand_data_analysis.py
│
├── simulator/
│   ├── charging_station.py
│   └── run_all_stations.py
│
├── .gitignore
└── README.md


EV Charging Simulation

The simulator currently generates data for five charging stations:

EVCS-001
EVCS-002
EVCS-003
EVCS-004
EVCS-005

The generated data includes charging power, battery level, temperature, energy delivered and charging status.


FastAPI Backend

The FastAPI backend receives charging telemetry using:
POST /charging-data
The incoming data is validated using Pydantic and then stored in PostgreSQL.


PostgreSQL

PostgreSQL is used to store the charging records.

The main fields are:
station_id
status
power
battery_level
temperature
energy_delivered
created_at
anomaly_status
Database credentials are kept outside the source code using environment variables and are excluded from GitHub.



Machine Learning

The project uses Isolation Forest for anomaly detection.

The model uses these features:

Power
Battery level
Temperature
Energy delivered

Each record is classified as either normal or anomalous.

The model is also evaluated using a train-test split and classification metrics.


Demand Prediction

The project also includes a demand prediction module for analyzing charging power.

The model is evaluated using:
MAE
RMSE
R²


Power BI Dashboard

The Power BI dashboard is used to analyze the charging data.

It includes:

Total charging records
Average battery level
Average charging power
Average temperature
Total energy delivered
Charging power over time
Battery level over time
Temperature over time
Energy delivered over time
Normal vs anomaly records
Normal vs anomaly by station
Average charging power by station
Average battery level by station
Average temperature by station
Energy delivered by station
Predicted charging power by station

The dashboard helps compare different charging stations and identify unusual charging behavior.



How to Run

1. Clone the repository
git clone https://github.com/uday99-hi/-Smart-EV-Charging-Platform.git
cd -Smart-EV-Charging-Platform

2. Create a virtual environment
python -m venv venv

3. Activate the environment
PowerShell:
.\venv\Scripts\Activate.ps1

4. Install the required packages
python -m pip install fastapi uvicorn pandas scikit-learn psycopg2-binary requests

5. Configure PostgreSQL
Make sure PostgreSQL is running and configure the database connection using environment variables.

Do not add database passwords or other sensitive information to GitHub.

6. Start the FastAPI server
python -m uvicorn backend.main:app --reload

The API will run at:
http://127.0.0.1:8000

7. Run the simulator
For one station:
python simulator/charging_station.py EVCS-001

For all stations:
python simulator/run_all_stations.py

8. Run anomaly detection
python -m ml.anomaly_detection

9. Evaluate the model
python -m ml.evaluate_model

10. Analyze anomalies
python -m ml.analyze_anomalies

11. Run demand prediction
python -m ml.demand_prediction


Future Improvements

Some possible improvements are:

Use real EV charging datasets
Add real-time anomaly alerts
Add predictive maintenance
Deploy the backend to the cloud
Add API authentication
Add more charging stations
Improve the demand prediction model
Automate Power BI data refresh


Project Goal

The main goal of this project is to build a complete system that takes EV charging data from simulation to storage, Machine Learning analysis and visualization.

The project gave me practical experience with backend development, PostgreSQL, Machine Learning, data analysis and Power BI.