import pandas as pd

from team_b.health import get_machine_health

def optimize_schedule(
    machines: pd.DataFrame,
    hours: list[int],
    required_machine_hours: int,
    electricity_prices: dict[int, float],
) -> pd.DataFrame:

    candidates = []

    for _, machine in machines.iterrows():

        # Avoid recommending machines with critical health.
        if machine["health_score"] < 50:
            continue

        for hour in hours:

            price = electricity_prices.get(hour)

            if price is None:
                continue

            health_factor = machine["health_score"] / 100

            price_factor = 1 / price

            score = health_factor * price_factor

            candidates.append({
                "equipment_id": machine["equipment_id"],
                "hour": hour,
                "health_score": machine["health_score"],
                "electricity_price": price,
                "score": score,
            })

    candidates = pd.DataFrame(candidates)

    if candidates.empty:
        return candidates

    candidates = candidates.sort_values(
        "score",
        ascending=False
    )

    return candidates.head(required_machine_hours)


def run_demo_schedule():
    machines = get_machine_health()

    hours = [8, 9, 10, 11]

    electricity_prices = {
        8: 2204.0655,
        9: 2204.0655,
        10: 2204.0655,
        11: 3100.0,
    }

    return optimize_schedule(
        machines=machines,
        hours=hours,
        required_machine_hours=3,
        electricity_prices=electricity_prices,
    )


if __name__ == "__main__":
    schedule = run_demo_schedule()

    print("\nRECOMMENDED SCHEDULE")
    print("=" * 60)

    if schedule.empty:
        print("No suitable machines available.")
    else:
        print(schedule.to_string(index=False))