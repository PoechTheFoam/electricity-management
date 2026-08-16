import sqlite3

import pandas as pd


def load_measurements(
    db_path: str = "measurements.db",
) -> pd.DataFrame:

    connection = sqlite3.connect(db_path)

    df = pd.read_sql(
        """
        SELECT
            timestamp,
            sensor_id,
            equipment_id,
            energy_kwh,
            power_kw,
            vibration_mm_s,
            temperature_c,
            pressure_bar,
            operating_hours
        FROM measurements
        ORDER BY timestamp
        """,
        connection,
    )

    connection.close()

    df["timestamp"] = pd.to_datetime(
        df["timestamp"]
    )

    return df


def calculate_total_energy(
    db_path: str = "measurements.db",
) -> float:

    connection = sqlite3.connect(db_path)

    result = connection.execute(
        """
        SELECT COALESCE(
            SUM(energy_kwh),
            0
        )
        FROM measurements
        """
    ).fetchone()[0]

    connection.close()

    return result


def get_emission_factor(
    db_path: str = "measurements.db",
) -> float:

    connection = sqlite3.connect(db_path)

    result = connection.execute(
        """
        SELECT factor_tco2_per_mwh
        FROM emission_factors
        ORDER BY year DESC
        LIMIT 1
        """
    ).fetchone()

    connection.close()

    if result is None:
        return 0.0

    return result[0]


def calculate_total_co2(
    db_path: str = "measurements.db",
) -> float:

    energy_kwh = calculate_total_energy(
        db_path
    )

    factor = get_emission_factor(
        db_path
    )

    energy_mwh = energy_kwh / 1000

    return energy_mwh * factor