# LƯU Ý DO CHƯA CÓ DỮ LIỆU THẬT
#  NÊN MỌI GIÁ TRỊ CHỈ MANG TÍNH BIỂU TRƯNG

from datetime import datetime

from database import get_measurements
from emissions import calculate_co2


def generate_report(year: int):
    rows = get_measurements()

    total_energy = sum(
        row[3]
        for row in rows
        if row[5] == "valid"
    )

    total_co2 = calculate_co2(total_energy, year)

    powers = [
        row[4]
        for row in rows
        if row[4] is not None
    ]

    peak_power = max(powers) if powers else None

    with open("energy_report.txt", "w", encoding="utf-8") as file:
        file.write("ENERGY & EMISSIONS REPORT\n")
        file.write("=========================\n\n")

        file.write(f"Reporting year: {year}\n")
        file.write(
            f"Generated: {datetime.now().isoformat()}\n\n"
        )

        file.write(
            f"Total electricity consumption: "
            f"{total_energy:.2f} kWh\n"
        )

        file.write(
            f"Estimated grid emissions: "
            f"{total_co2:.4f} tCO2\n"
        )

        if peak_power is not None:
            file.write(
                f"Peak electrical load: "
                f"{peak_power:.2f} kW\n"
            )

        file.write("\n")
        file.write(
            "NOTE: Prototype report. Regulatory compliance "
            "requirements must be verified against the applicable "
            "legal documents and reporting guidance.\n"
        )


if __name__ == "__main__":
    generate_report(2023)