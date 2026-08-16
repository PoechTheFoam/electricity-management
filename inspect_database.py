import sqlite3


DB_PATH = "measurements.db"


def inspect_database():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    tables = cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        ORDER BY name
    """).fetchall()

    if not tables:
        print("No tables found.")
        connection.close()
        return

    print("DATABASE TABLES")
    print("=" * 60)

    for (table_name,) in tables:
        print(f"\nTABLE: {table_name}")
        print("-" * 60)

        columns = cursor.execute(
            f"PRAGMA table_info({table_name})"
        ).fetchall()

        for column in columns:
            print(
                f"{column[1]:20} "
                f"{column[2]:10} "
                f"NOT NULL={bool(column[3])}"
            )

        rows = cursor.execute(
            f"SELECT * FROM {table_name} LIMIT 5"
        ).fetchall()

        print("\nSample rows:")

        for row in rows:
            print(row)

    connection.close()


if __name__ == "__main__":
    inspect_database()