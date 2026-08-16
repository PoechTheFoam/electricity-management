from sklearn.ensemble import IsolationForest

from team_b.features import load_measurements, prepare_features


FEATURE_COLUMNS = [
    "power_kw",
    "vibration_mm_s",
    "temperature_c",
    "pressure_bar",
    "operating_hours",
]


def detect_anomalies(df):
    model = IsolationForest(
        contamination=0.1,
        random_state=42
    )

    X = df[FEATURE_COLUMNS]

    predictions = model.fit_predict(X)
    scores = model.decision_function(X)

    result = df.copy()

    result["anomaly"] = predictions == -1

    # Convert sklearn's score into a more intuitive
    # anomaly score where higher = more anomalous.
    result["anomaly_score"] = -scores

    return result


def run_anomaly_detection():
    df = load_measurements()
    df = prepare_features(df)

    return detect_anomalies(df)


if __name__ == "__main__":
    result = run_anomaly_detection()

    print(
        result[
            [
                "timestamp",
                "equipment_id",
                "anomaly",
                "anomaly_score",
            ]
        ]
    )