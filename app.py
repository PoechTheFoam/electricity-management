import os
import sqlite3

import pandas as pd
import plotly.express as px
import streamlit as st

from team_a.emissions import add_emission_factor

from team_b.anomaly import run_anomaly_detection
from team_b.health import calculate_health_scores
from team_b.scheduling import run_demo_schedule


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Electricity Management",
    layout="wide",
)

st.title("⚡ Electricity Management System")
st.caption(
    "Prototype dashboard integrating Team A's data pipeline "
    "with Team B's AI analysis."
)


DB_PATH = "measurements.db"


# ============================================================
# LOAD TEAM A DATA
# ============================================================

if not os.path.exists(DB_PATH):
    st.error(
        "Database not found. Please run Team A's data pipeline first."
    )
    st.stop()


# Make sure emission factors exist.
add_emission_factor()


connection = sqlite3.connect(DB_PATH)


measurements = pd.read_sql(
    """
    SELECT
        timestamp,
        equipment_id,
        energy_kwh,
        power_kw,
        vibration_mm_s,
        temperature_c,
        pressure_bar,
        operating_hours
    FROM measurements
    """,
    connection,
)

connection.close()


if measurements.empty:
    st.warning("No measurements found in the database.")
    st.stop()


measurements["timestamp"] = pd.to_datetime(measurements["timestamp"])


# ============================================================
# TEAM A: ENERGY OVERVIEW
# ============================================================

st.header("1. Energy Monitoring")

total_energy = measurements["energy_kwh"].sum()

average_power = measurements["power_kw"].mean()

max_power = measurements["power_kw"].max()


metric1, metric2, metric3 = st.columns(3)

metric1.metric(
    "Total Energy",
    f"{total_energy:,.1f} kWh",
)

metric2.metric(
    "Average Power",
    f"{average_power:,.1f} kW",
)

metric3.metric(
    "Peak Power",
    f"{max_power:,.1f} kW",
)


# ============================================================
# LOAD CHART
# ============================================================

st.subheader("Load Profile")

load_profile = (
    measurements
    .groupby("timestamp", as_index=False)["power_kw"]
    .sum()
)

load_chart = px.line(
    load_profile,
    x="timestamp",
    y="power_kw",
    labels={
        "timestamp": "Time",
        "power_kw": "Total Power (kW)",
    },
    title="Total Factory Load Profile",
)

st.plotly_chart(
    load_chart,
    use_container_width=True,
)
# ============================================================
# SENSOR DATA
# ============================================================

st.subheader("Sensor Measurements")

sensor_columns = [
    "timestamp",
    "equipment_id",
    "power_kw",
    "energy_kwh",
    "vibration_mm_s",
    "temperature_c",
    "pressure_bar",
]

st.dataframe(
    measurements[sensor_columns],
    use_container_width=True,
)


# ============================================================
# TEAM B: ANOMALY DETECTION
# ============================================================

st.header("2. AI Anomaly Detection")

with st.spinner("Running anomaly detection..."):

    anomaly_results = run_anomaly_detection()


anomaly_count = int(
    anomaly_results["anomaly"].sum()
)

total_observations = len(anomaly_results)

anomaly_rate = (
    anomaly_count / total_observations
    if total_observations > 0
    else 0
)


metric1, metric2 = st.columns(2)

metric1.metric(
    "Detected Anomalies",
    anomaly_count,
)

metric2.metric(
    "Anomaly Rate",
    f"{anomaly_rate:.1%}",
)


# Show anomalous observations only.

st.subheader("Detected Anomalies")

anomalies = anomaly_results[
    anomaly_results["anomaly"]
].copy()


if anomalies.empty:

    st.success("No anomalies detected.")

else:

    st.dataframe(
        anomalies,
        use_container_width=True,
    )


st.info(
    "Prototype limitation: the Isolation Forest contamination "
    "parameter is provisional and has not yet been calibrated "
    "using historical machine-failure data."
)


# ============================================================
# TEAM B: MACHINE HEALTH
# ============================================================

st.header("3. Equipment Health")

health_results = calculate_health_scores(
    anomaly_results
)


# Aggregate measurement-level health into machine-level health.

machine_health = (
    health_results
    .groupby("equipment_id")
    .agg(
        health_score=("health_score", "mean"),
        anomaly_rate=("anomaly", "mean"),
        measurements=("equipment_id", "count"),
    )
    .reset_index()
)


def get_status(score):

    if score >= 80:
        return "🟢 Normal"

    if score >= 50:
        return "🟡 Warning"

    return "🔴 Critical"


machine_health["status"] = (
    machine_health["health_score"]
    .apply(get_status)
)


st.dataframe(
    machine_health[
        [
            "equipment_id",
            "health_score",
            "anomaly_rate",
            "measurements",
            "status",
        ]
    ],
    use_container_width=True,
)


st.info(
    "Prototype limitation: the health score is derived from "
    "normalized anomaly scores. It is not a validated probability "
    "of equipment failure."
)


# ============================================================
# TEAM B: SCHEDULING
# ============================================================

st.header("4. AI Scheduling Recommendation")

schedule = run_demo_schedule()


if schedule.empty:

    st.warning(
        "No suitable machines were found for the selected "
        "scheduling scenario."
    )

else:

    st.dataframe(
        schedule,
        use_container_width=True,
    )


st.info(
    "Prototype limitation: scheduling currently ranks "
    "machine-hour combinations using equipment health and "
    "electricity price. Production capacity and job dependencies "
    "are not yet modeled."
)


# ============================================================
# CO2 IMPACT
# ============================================================

st.header("5. Carbon Impact")


connection = sqlite3.connect(DB_PATH)

emission_factor = pd.read_sql(
    """
    SELECT
        factor_tco2_per_mwh,
        year,
        source
    FROM emission_factors
    ORDER BY year DESC
    LIMIT 1
    """,
    connection,
)

connection.close()


if emission_factor.empty:

    st.warning(
        "No emission factor was found."
    )

else:

    factor = emission_factor.iloc[0]["factor_tco2_per_mwh"]

    year = emission_factor.iloc[0]["year"]

    source = emission_factor.iloc[0]["source"]

    total_mwh = total_energy / 1000

    total_co2 = total_mwh * factor

    metric1, metric2 = st.columns(2)

    metric1.metric(
        "Estimated CO₂",
        f"{total_co2:.3f} tCO₂",
    )

    metric2.metric(
        "Emission Factor",
        f"{factor:.4f} tCO₂/MWh",
    )

    st.caption(
        f"Emission factor year: {year} | Source: {source}"
    )


