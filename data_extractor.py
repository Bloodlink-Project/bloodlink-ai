import pandas as pd
from sqlalchemy import create_engine, text
from config import DATABASE_URI

engine = create_engine(DATABASE_URI)

query = """
WITH unnested_data AS (
  SELECT 
    bpi.prediction_id,
    bpi.hospital_id,
    bpi.blood_group,
    h.name AS hospital_name,
    dp.temperature,
    dp.events,
    json_array_elements_text(bpi.dates::json)::date AS date,
    json_array_elements_text(bpi.predicted_units::json)::float AS blood_demand
  FROM blood_demand_prediction_items bpi
  JOIN blood_demand_predictions dp ON bpi.prediction_id = dp.id
  JOIN hospitals h ON bpi.hospital_id = h.id
)
SELECT 
  date AS "Date",
  hospital_name AS "Hospital",
  blood_group AS "BloodGroup",
  temperature AS "Temperature",
  events AS "Events",
  blood_demand AS "BloodDemand",
  CASE WHEN EXTRACT(DOW FROM date) BETWEEN 1 AND 5 THEN 1 ELSE 0 END AS "Weekday",
  CASE WHEN EXTRACT(DOW FROM date) IN (0, 6) THEN 1 ELSE 0 END AS "Weekend"
FROM unnested_data
ORDER BY date, hospital_name, blood_group;
"""

with engine.connect() as connection:
    df = pd.read_sql(text(query), connection)


df.to_csv("blood_demand_predictions.csv", index=False)