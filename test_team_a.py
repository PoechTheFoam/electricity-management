import sqlite3
from pathlib import Path


DB_PATH = Path("measurements.db")


def test_database_exists():
    assert DB_PATH.exists(), "measurements.db does not exist"


def test_required_tables_exist():
    connection = sqlite3.connect(DB_PATH)

    tables = {
        row[0]
        for row in connection.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
        """)
    }

    connection.close()

    required = {
        "measurements",
        "equipment",
        "emission_factors",
    }

    missing = required - tables

    assert not missing, f"Missing tables: {missing}"


def test_measurements_exist():
    connection = sqlite3.connect(DB_PATH)

    count = connection.execute(
        "SELECT COUNT(*) FROM measurements"
    ).fetchone()[0]

    connection.close()

    assert count > 0, "measurements table is empty"


def test_no_invalid_energy():
    connection = sqlite3.connect(DB_PATH)

    invalid_count = connection.execute("""
        SELECT COUNT(*)
        FROM measurements
        WHERE energy_kwh < 0
    """).fetchone()[0]

    connection.close()

    assert invalid_count == 0, (
        f"Found {invalid_count} measurements with negative energy"
    )


def test_equipment_exists():
    connection = sqlite3.connect(DB_PATH)

    count = connection.execute(
        "SELECT COUNT(*) FROM equipment"
    ).fetchone()[0]

    connection.close()

    assert count > 0, "equipment table is empty"


if __name__ == "__main__":
    tests = [
        test_database_exists,
        test_required_tables_exist,
        test_measurements_exist,
        test_no_invalid_energy,
        test_equipment_exists,
    ]

    for test in tests:
        test()
        print(f"PASS: {test.__name__}")

    print("\nAll Team A tests passed.")