import csv
import random
from datetime import datetime, timedelta


OUTPUT_FILE = "data.csv"

START_TIME = datetime(2026, 8, 16, 8, 0)

SAMPLES_PER_MACHINE = 60


def generate_measurements():
    random.seed(42)

    rows = []

    machines = []

    # 30 cutting machines
    for i in range(1, 31):
        machines.append(
            (
                f"MC-{i:02d}",
                "cutting_machine",
                0.85,
            )
        )

    # 24 sewing machines
    for i in range(1, 25):
        machines.append(
            (
                f"MM-{i:02d}",
                "sewing_machine",
                0.40,
            )
        )

    for equipment_id, machine_type, rated_power in machines:

        operating_hours = 0.0

        for minute in range(SAMPLES_PER_MACHINE):

            timestamp = START_TIME + timedelta(
                minutes=minute
            )

            # -----------------------------------------
            # Normal power behavior
            # -----------------------------------------

            power_kw = rated_power * random.uniform(
                0.70,
                1.00,
            )

            # -----------------------------------------
            # Normal sensor behavior
            # -----------------------------------------

            vibration = random.uniform(
                1.5,
                2.5,
            )

            temperature = random.uniform(
                38,
                45,
            )

            pressure = random.uniform(
                2.0,
                3.0,
            )

            # -----------------------------------------
            # Simulated degradation: MC-07
            # -----------------------------------------

            if equipment_id == "MC-07" and minute >= 40:

                degradation = minute - 40

                power_kw *= 1 + degradation * 0.01

                vibration += degradation * 0.10

                temperature += degradation * 0.30

            # -----------------------------------------
            # Simulated sudden anomaly: MM-13
            # -----------------------------------------

            if equipment_id == "MM-13" and minute >= 45:

                power_kw *= 1.35

                vibration += 3.0

                temperature += 10

            # -----------------------------------------
            # Energy consumed during one minute
            # -----------------------------------------

            energy_kwh = power_kw / 60

            operating_hours += 1 / 60

            rows.append(
                {
                    "timestamp": timestamp.isoformat(),
                    "sensor_id": f"S-{equipment_id}",
                    "equipment_id": equipment_id,
                    "energy_kwh": round(
                        energy_kwh,
                        5,
                    ),
                    "power_kw": round(
                        power_kw,
                        3,
                    ),
                    "vibration_mm_s": round(
                        vibration,
                        3,
                    ),
                    "temperature_c": round(
                        temperature,
                        2,
                    ),
                    "pressure_bar": round(
                        pressure,
                        3,
                    ),
                    "operating_hours": round(
                        operating_hours,
                        3,
                    ),
                }
            )

    return rows


def write_csv(rows):

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8",
    ) as file:

        fieldnames = [
            "timestamp",
            "sensor_id",
            "equipment_id",
            "energy_kwh",
            "power_kw",
            "vibration_mm_s",
            "temperature_c",
            "pressure_bar",
            "operating_hours",
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
        )

        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    rows = generate_measurements()
    write_csv(rows)