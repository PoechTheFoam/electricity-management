import pandas as pd

from team_b.anomaly import run_anomaly_detection

def calculate_health_scores(df: pd.DataFrame) -> pd.DataFrame:
    result = df.copy()

    minimum = result["anomaly_score"].min()
    maximum = result["anomaly_score"].max()

    if maximum == minimum:
        result["health_score"] = 100.0
    else:
        normalized = (
            (result["anomaly_score"] - minimum)
            / (maximum - minimum)
        )

        result["health_score"] = (
            100 * (1 - normalized)
        ).clip(0, 100)

    def classify(score):
        if score >= 80:
            return "Normal"
        elif score >= 50:
            return "Warning"
        else:
            return "Critical"

    result["status"] = result["health_score"].apply(classify)

    return result


def get_machine_health() -> pd.DataFrame:
    anomaly_results = run_anomaly_detection()

    return calculate_health_scores(anomaly_results)


if __name__ == "__main__":
    result = get_machine_health()

    print(
        result[
            [
                "equipment_id",
                "health_score",
                "status",
                "anomaly_score",
            ]
        ]
    )