import csv
import sqlite3
from datetime import datetime

from database import DB_PATH
from team_a.measurement import Measurement


MAX_ENERGY_KWH = 100


def load_csv(filename: str) -> list[Measurement]:

    measurements = []

    with open(
        filename,
        newline="",
        encoding="utf-8",
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            try:
                measurement = Measurement(
                    timestamp=datetime.fromisoformat(
                        row["timestamp"]
                    ),

                    sensor_id=row["sensor_id"],

                    equipment_id=row["equipment_id"],

                    energy_kwh=float(
                        row["energy_kwh"]
                    ),

                    power_kw=(
                        float(row["power_kw"])
                        if row["power_kw"]
                        else None
                    ),

                    vibration_mm_s=(
                        float(row["vibration_mm_s"])
                        if row["vibration_mm_s"]
                        else None
                    ),

                    temperature_c=(
                        float(row["temperature_c"])
                        if row["temperature_c"]
                        else None
                    ),

                    pressure_bar=(
                        float(row["pressure_bar"])
                        if row["pressure_bar"]
                        else None
                    ),

                    operating_hours=(
                        float(row["operating_hours"])
                        if row["operating_hours"]
                        else None
                    ),
                )

            except (
                ValueError,
                KeyError,
            ):
                continue

            if validate(measurement):
                measurements.append(measurement)

    return measurements


def validate(measurement: Measurement) -> bool:

    # Energy
    if measurement.energy_kwh < 0:
        return False

    if measurement.energy_kwh > MAX_ENERGY_KWH:
        return False

    # Power
    if (
        measurement.power_kw is not None
        and measurement.power_kw < 0
    ):
        return False

    # Vibration
    if (
        measurement.vibration_mm_s is not None
        and measurement.vibration_mm_s < 0
    ):
        return False

    # Temperature
    if (
        measurement.temperature_c is not None
        and measurement.temperature_c < -50
    ):
        return False

    # Pressure
    if (
        measurement.pressure_bar is not None
        and measurement.pressure_bar < 0
    ):
        return False

    # Operating hours
    if (
        measurement.operating_hours is not None
        and measurement.operating_hours < 0
    ):
        return False

    return True


def insert_measurements(
    measurements: list[Measurement],
    db_path: str = DB_PATH,
):

    connection = sqlite3.connect(db_path)

    connection.executemany(
        """
        INSERT INTO measurements (
            timestamp,
            sensor_id,
            equipment_id,
            energy_kwh,
            power_kw,
            vibration_mm_s,
            temperature_c,
            pressure_bar,
            operating_hours
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (
                measurement.timestamp.isoformat(),
                measurement.sensor_id,
                measurement.equipment_id,
                measurement.energy_kwh,
                measurement.power_kw,
                measurement.vibration_mm_s,
                measurement.temperature_c,
                measurement.pressure_bar,
                measurement.operating_hours,
            )
            for measurement in measurements
        ],
    )

    connection.commit()
    connection.close()