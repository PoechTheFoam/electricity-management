import csv
import sqlite3
from datetime import datetime

from measurement import Measurement
from database import insert_measurement, create_database,get_measurements

MAX_ENERGY_KWH = 100 #Giá trị xấp xỉ dùng cho prototype 

def load_csv(filename: str) -> list[Measurement]:
    measurements = []

    with open(filename, newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                measurement = Measurement(
                    timestamp=datetime.fromisoformat(row["timestamp"]),
                    sensor_id=row["sensor_id"],
                    equipment_id=row["equipment_id"],
                    energy_kwh=float(row["energy_kwh"]),
                    power_kw=float(row["power_kw"])
                    if row["power_kw"]
                    else None,
                )
            except (ValueError,KeyError) as error:
                print("Could not parse row:", row)
                print("Reason:", error)
                continue


            measurements.append(measurement)

    return measurements


data = load_csv("data.csv")

create_database()

def validate(measurement: Measurement) -> list[str]:
    errors = []

    if measurement.energy_kwh < 0:
        errors.append("negative energy")

    if measurement.power_kw is not None and measurement.power_kw < 0:
        errors.append("negative power")

    if measurement.energy_kwh > MAX_ENERGY_KWH:
        errors.append("energy exceeds expected range")

    return errors

for measurement in data:
    errors = validate(measurement)

    if not errors:
        insert_measurement(measurement)

def ingest(filename: str):
    create_database()

    measurements = load_csv(filename)

    for measurement in measurements:
        errors = validate(measurement)

        if not errors:
            insert_measurement(measurement)


if __name__ == "__main__":
    ingest("data.csv")