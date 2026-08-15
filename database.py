import sqlite3

from measurement import Measurement


DATABASE = "measurements.db"


def create_database():
    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS measurements (
            id INTEGER PRIMARY KEY,
            timestamp TEXT NOT NULL,
            sensor_id TEXT NOT NULL,
            equipment_id TEXT NOT NULL,
            energy_kwh REAL NOT NULL,
            power_kw REAL,
            UNIQUE(timestamp, sensor_id)
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS emission_factors (
            year INTEGER PRIMARY KEY,
            factor_tco2_per_mwh REAL NOT NULL,
            source TEXT NOT NULL,
            version TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def insert_measurement(measurement: Measurement):
    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        INSERT OR IGNORE INTO measurements
            (
                timestamp,
                sensor_id,
                equipment_id,
                energy_kwh,
                power_kw
            )
        VALUES (?, ?, ?, ?, ?)
    """, (
        measurement.timestamp.isoformat(),
        measurement.sensor_id,
        measurement.equipment_id,
        measurement.energy_kwh,
        measurement.power_kw
    ))

    connection.commit()
    connection.close()


def get_measurements(
    start_time=None,
    end_time=None,
    equipment_id=None
):
    connection = sqlite3.connect(DATABASE)

    query = """
        SELECT
            timestamp,
            sensor_id,
            equipment_id,
            energy_kwh,
            power_kw
        FROM measurements
        WHERE 1 = 1
    """

    parameters = []

    if start_time is not None:
        query += " AND timestamp >= ?"
        parameters.append(start_time.isoformat())

    if end_time is not None:
        query += " AND timestamp <= ?"
        parameters.append(end_time.isoformat())

    if equipment_id is not None:
        query += " AND equipment_id = ?"
        parameters.append(equipment_id)

    query += " ORDER BY timestamp"

    rows = connection.execute(query, parameters).fetchall()

    connection.close()

    return rows