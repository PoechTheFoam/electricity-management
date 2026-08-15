import matplotlib.pyplot as plt

from database import get_measurements


def create_load_chart():
    rows = get_measurements()

    timestamps = []
    power = []

    for row in rows:
        timestamp = row[0]
        power_kw = row[4]

        if power_kw is not None:
            timestamps.append(timestamp)
            power.append(power_kw)

    plt.figure(figsize=(10, 5))

    plt.plot(timestamps, power)

    plt.xlabel("Time")
    plt.ylabel("Power (kW)")
    plt.title("Factory Electrical Load")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("load_chart.png")
    plt.close()


if __name__ == "__main__":
    create_load_chart()