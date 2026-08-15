import csv
from datetime import datetime

from measurement import Measurement


def load_csv(filename: str) -> list[Measurement]:
    measurements = []

    with open(filename, newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            measurement = Measurement(
                timestamp=datetime.fromisoformat(row["timestamp"]),
                sensor_id=row["sensor_id"],
                equipment_id=row["equipment_id"],
                energy_kwh=float(row["energy_kwh"]),
                power_kw=float(row["power_kw"])
                    if row["power_kw"]
                    else None,
            )

            measurements.append(measurement)

    return measurements


data = load_csv("data lỗi.csv")

for measurement in data:
    print(measurement)

def validate(measurement: Measurement) -> list[str]:
    errors = []

    if measurement.energy_kwh < 0:
        errors.append("negative energy")

    if measurement.power_kw is not None and measurement.power_kw < 0:
        errors.append("negative power")

    return errors

for measurement in data:
    errors = validate(measurement)

    if errors:
        print("INVALID:", measurement, errors)
    else:
        print("VALID:", measurement)