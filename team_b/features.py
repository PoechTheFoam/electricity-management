import sqlite3
import pandas as pd


DB_PATH = "measurements.db"


FEATURE_COLUMNS = [
    "power_kw",
    "vibration_mm_s",
    "temperature_c",
    "pressure_bar",
    "operating_hours",
]


def load_measurements() -> pd.DataFrame:
    connection = sqlite3.connect(DB_PATH)

    query = """
        SELECT
            timestamp,
            equipment_id,
            power_kw,
            vibration_mm_s,
            temperature_c,
            pressure_bar,
            operating_hours
        FROM measurements
        WHERE power_kw IS NOT NULL
    """

    df = pd.read_sql_query(query, connection)

    connection.close()

    if df.empty:
        raise ValueError("No measurement data found.")

    return df


def prepare_features(df: pd.DataFrame) -> pd.DataFrame:
    result = df.copy()

    for column in FEATURE_COLUMNS:
        result[column] = pd.to_numeric(
            result[column],
            errors="coerce"
        )

    result[FEATURE_COLUMNS] = (
        result[FEATURE_COLUMNS]
        .fillna(result[FEATURE_COLUMNS].median())
    )

    return result