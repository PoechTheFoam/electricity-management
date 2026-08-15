from database import DATABASE
import sqlite3


def add_emission_factors():
    connection = sqlite3.connect(DATABASE)

    factors = [
        (
            2022,
            0.6766,
            "Cục Biến đổi khí hậu, Công văn 327/BĐKH-PTCBT",
            "official"
        ),
        (
            2023,
            0.6592,
            "Cục Biến đổi khí hậu, Công văn 1726/BĐKH-PTCBT",
            "official"
        ),
    ]

    connection.executemany("""
        INSERT OR REPLACE INTO emission_factors
            (
                year,
                factor_tco2_per_mwh,
                source,
                version
            )
        VALUES (?, ?, ?, ?)
    """, factors)

    connection.commit()
    connection.close()


def get_emission_factor(year: int):
    connection = sqlite3.connect(DATABASE)

    row = connection.execute("""
        SELECT factor_tco2_per_mwh
        FROM emission_factors
        WHERE year = ?
    """, (year,)).fetchone()

    connection.close()

    if row is None:
        raise ValueError(
            f"No emission factor available for year {year}"
        )

    return row[0]


def calculate_co2(energy_kwh: float, year: int):
    factor = get_emission_factor(year)

    # factor is tCO2/MWh
    energy_mwh = energy_kwh / 1000

    return energy_mwh * factor