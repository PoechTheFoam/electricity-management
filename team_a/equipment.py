import sqlite3

from database import DB_PATH


def add_prototype_equipment(db_path: str = DB_PATH):
    connection = sqlite3.connect(db_path)

    equipment = []

    # 30 cutting machines
    for i in range(1, 31):
        equipment.append(
            (
                f"MC-{i:02d}",
                "cutting_machine",
                0.85,
            )
        )

    # 24 sewing machines
    for i in range(1, 25):
        equipment.append(
            (
                f"MM-{i:02d}",
                "sewing_machine",
                0.40,
            )
        )

    connection.executemany(
        """
        INSERT OR REPLACE INTO equipment (
            equipment_id,
            machine_type,
            rated_power_kw
        )
        VALUES (?, ?, ?)
        """,
        equipment,
    )

    connection.commit()
    connection.close()


if __name__ == "__main__":
    add_prototype_equipment()