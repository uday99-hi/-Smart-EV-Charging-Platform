import pandas as pd
from database.connection import get_connection
from sklearn.ensemble import RandomForestRegressor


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
# Convert timestamp
# ==============================

df["created_at"] = pd.to_datetime(df["created_at"])


# ==============================
# Create time features
# ==============================

df["hour"] = df["created_at"].dt.hour
df["day_of_week"] = df["created_at"].dt.dayofweek
df["day_of_month"] = df["created_at"].dt.day
df["month"] = df["created_at"].dt.month
df["is_weekend"] = (df["day_of_week"] >= 5).astype(int)


# ==============================
# Historical Power Features
# ==============================

# Sort data by station and time
df = df.sort_values( "created_at")


# Previous power reading for each station
df["previous_power"] = (
    df.groupby("station_id")["power"]
    .shift(1)
)


# Rolling average of recent power readings
df["rolling_power"] = (
    df.groupby("station_id")["power"]
    .transform(
        lambda x: x.shift(1).rolling(window=3).mean()
    )
)


# Remove records where historical values
# are not available
df = df.dropna(
    subset=["previous_power", "rolling_power"]
)


print("\nHistorical Features")
print("-------------------")

print(
    df[
        [
            "station_id",
            "created_at",
            "power",
            "previous_power",
            "rolling_power"
        ]
    ].head(10).to_string(index=False)
)

# ==============================
# Check features
# ==============================

print("Demand prediction features")
print("--------------------------")

print(df.head(10).to_string(index=False))

print("\nFeature columns")
print("----------------")

print(df.columns.tolist())


print("\nDemand feature preparation completed successfully!")

# ==============================
# Prepare ML features
# ==============================

features = [
    "station_id",
    "hour",
    "day_of_week",
    "day_of_month",
    "month",
    "is_weekend",
    "previous_power",
    "rolling_power"
]

X = df[features]
y = df["power"]


print("\nFeatures used for prediction")
print("----------------------------")

print(features)

print("\nTarget variable")
print("----------------")

print("power")


print("\nTraining dataset shape")
print("----------------------")

print("X:", X.shape)
print("y:", y.shape)


from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder


# ==============================
# Encode station ID
# ==============================

categorical_features = ["station_id"]

numeric_features = [
    "hour",
    "day_of_week",
    "day_of_month",
    "month",
    "is_weekend"
]

preprocessor = ColumnTransformer(
    transformers=[
        (
            "station",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        )
    ],
    remainder="passthrough"
)


X_encoded = preprocessor.fit_transform(X)


# ==============================
# Train-Test Split
# ==============================

# ==============================
# Chronological Train-Test Split
# ==============================

split_index = int(len(X_encoded) * 0.8)

X_train = X_encoded[:split_index]
X_test = X_encoded[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]


print("\nChronological Train-Test Split")
print("------------------------------")

print("Training records:", len(X_train))
print("Testing records:", len(X_test))


print("\nEncoded dataset")
print("----------------")

print("X:", X_encoded.shape)

print("\nTrain-Test Split")
print("----------------")

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# ==============================
# Train Random Forest Model
# ==============================

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)


print("\nRandom Forest model trained successfully!")

from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np

model.fit(X_train, y_train)

# ==============================
# Make predictions
# ==============================

y_pred = model.predict(X_test)


# ==============================
# Evaluate Model
# ==============================

mae = mean_absolute_error(y_test, y_pred)

rmse = np.sqrt(mean_squared_error(y_test, y_pred))

r2 = r2_score(y_test, y_pred)


print("\nPrediction Model Evaluation")
print("---------------------------")

print("MAE :", round(mae, 2), "kW")
print("RMSE:", round(rmse, 2), "kW")
print("R²  :", round(r2, 2))

# ==============================
# Prediction Results
# ==============================

prediction_results = df.iloc[-len(y_test):].copy()

prediction_results["actual_power"] = y_test.values
prediction_results["predicted_power"] = y_pred


print("\nPrediction Results")
print("------------------")

print(
    prediction_results[
        [
            "station_id",
            "created_at",
            "actual_power",
            "predicted_power"
        ]
    ].head(10).to_string(index=False)
)

# ==============================
# Save Predictions to PostgreSQL
# ==============================

from datetime import datetime

save_conn = get_connection()

insert_query = """
INSERT INTO charging_power_predictions
(
    station_id,
    created_at,
    actual_power,
    predicted_power,
    prediction_error
)
VALUES (%s, %s, %s, %s, %s)
"""

cursor = save_conn.cursor()

for _, row in prediction_results.iterrows():

    prediction_error = (
        row["actual_power"] - row["predicted_power"]
    )

    cursor.execute(
        insert_query,
        (
            row["station_id"],
            row["created_at"],
            float(row["actual_power"]),
            float(row["predicted_power"]),
            float(prediction_error)
        )
    )

save_conn.commit()

cursor.close()
save_conn.close()


print("\nPredictions saved successfully!")
print("Records saved:", len(prediction_results))