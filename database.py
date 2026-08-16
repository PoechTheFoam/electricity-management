import sqlite3


DB_PATH = "measurements.db"


def create_database(db_path: str = DB_PATH):
    connection = sqlite3.connect(db_path)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS equipment (
            equipment_id TEXT PRIMARY KEY,
            machine_type TEXT NOT NULL,
            rated_power_kw REAL NOT NULL
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS measurements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            sensor_id TEXT NOT NULL,
            equipment_id TEXT NOT NULL,

            energy_kwh REAL NOT NULL,
            power_kw REAL,

            vibration_mm_s REAL,
            temperature_c REAL,
            pressure_bar REAL,
            operating_hours REAL,

            FOREIGN KEY (equipment_id)
                REFERENCES equipment(equipment_id)
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS emission_factors (
            year INTEGER PRIMARY KEY,
            factor_tco2_per_mwh REAL NOT NULL,
            source TEXT
        )
    """)

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_database()