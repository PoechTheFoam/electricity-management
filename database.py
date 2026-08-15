import sqlite3

from measurement import Measurement


def create_database():
    connection = sqlite3.connect("measurements.db")

    connection.execute("""
        CREATE TABLE measurements (
        id INTEGER PRIMARY KEY,
        timestamp TEXT,
        sensor_id TEXT,
        equipment_id TEXT,
        energy_kwh REAL,
        power_kw REAL
        )
    """)
    
    connection.close()

def insert_measurement(measurement: Measurement):
    connection=sqlite3.connect("measurements.db")
    connection.execute("""
    INSERT INTO measurements
    (timestamp, sensor_id, equipment_id, energy_kwh, power_kw)
    VALUES (?, ?, ?, ?, ?)
    """, (
    measurement.timestamp.isoformat(),
    measurement.sensor_id,
    measurement.equipment_id,
    measurement.energy_kwh,
    measurement.power_kw,
    ))
    connection.commit()
    connection.close()

create_database()