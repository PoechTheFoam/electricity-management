import sqlite3

from database import DB_PATH


PROTOTYPE_YEAR = 2023
PROTOTYPE_FACTOR = 0.6592

PROTOTYPE_SOURCE = (
    "Vietnam grid emission factor, 2023 "
    "(prototype reference value)"
)


def add_emission_factor(
    db_path: str = DB_PATH,
):

    connection = sqlite3.connect(db_path)

    connection.execute(
        """
        INSERT OR REPLACE INTO emission_factors (
            year,
            factor_tco2_per_mwh,
            source
        )
        VALUES (?, ?, ?)
        """,
        (
            PROTOTYPE_YEAR,
            PROTOTYPE_FACTOR,
            PROTOTYPE_SOURCE,
        ),
    )

    connection.commit()
    connection.close()