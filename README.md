# GridSense

GridSense is a prototype electricity management system designed to demonstrate an end-to-end industrial energy monitoring workflow: from sensor data ingestion and validation to anomaly detection, equipment health analysis, scheduling recommendations, carbon estimation, and dashboard visualization.

The current prototype uses simulated sensor data and is intended as a proof of concept rather than a production-ready industrial monitoring platform.

## Overview

GridSense demonstrates the following pipeline:

**Input → Data Processing → Analysis → Decision Support → Visualization**

The system is divided into three main layers:

* **Data & Infrastructure Layer** — standardizes, validates, stores, and prepares equipment-level energy and sensor data.
* **AI & Decision Layer** — detects anomalous operating patterns, estimates equipment health, and generates electricity-cost-aware scheduling recommendations.
* **Dashboard Layer** — presents energy, sensor, AI, scheduling, and carbon-impact outputs in a unified Streamlit interface.

## Features

### Energy Monitoring

* Total electricity consumption
* Average electrical power
* Peak electrical power
* Equipment-level energy measurements
* Aggregated load-profile visualization

### Sensor Monitoring

The prototype supports measurements including:

* Electrical power
* Energy consumption
* Vibration
* Temperature
* Pressure
* Operating hours

### Data Validation

Incoming records are parsed and checked before being stored.

Current validation includes:

* malformed timestamps or numeric values;
* negative energy or power values;
* energy values outside provisional prototype ranges;
* missing optional measurements.

Invalid records are excluded from downstream analysis.

### Anomaly Detection

GridSense applies an **Isolation Forest** model to equipment measurements using features such as:

* power;
* vibration;
* temperature;
* pressure;
* operating hours.

The model outputs anomaly flags and anomaly scores.

An anomaly is treated as an observation requiring further investigation, not as proof of equipment failure.

### Equipment Health Scoring

An equipment-level health indicator is derived from anomaly-analysis results.

The dashboard presents:

* equipment ID;
* health score;
* anomaly rate;
* number of analyzed measurements;
* operational status.

The current health score is a prototype indicator and has not been validated as a probability of failure.

### Scheduling Recommendations

The prototype ranks possible equipment-operation time combinations using:

* equipment health;
* electricity price;
* available operating periods.

The resulting recommendation favors lower-cost periods while avoiding equipment associated with elevated risk.

### Carbon Emission Estimation

Electricity-related emissions are estimated using:

`CO₂ emissions = Electricity consumption × Grid emission factor`

Energy measurements are converted from kWh to MWh before applying the selected emission factor.

Emission factors are stored separately with their reporting year and source so that they can be updated without changing the calculation logic.

## Data Pipeline

Each incoming measurement is converted into a standardized structure:

| Field             | Description                                     |
| ----------------- | ----------------------------------------------- |
| `timestamp`       | Time at which the measurement was recorded      |
| `sensor_id`       | Identifier of the sensor                        |
| `equipment_id`    | Equipment associated with the measurement       |
| `energy_kwh`      | Energy consumed during the measurement interval |
| `power_kw`        | Electrical power                                |
| `vibration_mm_s`  | Equipment vibration                             |
| `temperature_c`   | Equipment temperature                           |
| `pressure_bar`    | Equipment pressure                              |
| `operating_hours` | Equipment operating-hour information            |

In the current prototype, `energy_kwh` represents energy consumed during each measurement interval rather than a cumulative meter reading.

## Data Storage

Validated measurements are stored in a local **SQLite** database.

Static equipment information is stored separately from time-varying sensor measurements. Equipment metadata can include:

* equipment ID;
* equipment type;
* rated power;
* equipment category.

Emission factors are also stored separately with their reporting year and source.

SQLite was selected for simplicity during prototyping. A production deployment would require a more scalable time-series or industrial data-storage architecture.

## Dashboard

The **Streamlit** dashboard acts as the presentation layer for backend outputs.

It currently displays:

* total energy consumption;
* average and peak power;
* aggregated load profiles;
* sensor measurements;
* anomaly counts and anomaly rates;
* anomalous observations;
* equipment health scores;
* equipment operational status;
* recommended operating periods;
* estimated CO₂ emissions;
* emission factor used.

The dashboard does not independently perform the core data processing or AI analysis. It consumes outputs generated by the backend modules.

## Prototype Outputs

| Processing Stage       | Output                               |
| ---------------------- | ------------------------------------ |
| Data ingestion         | Validated standardized measurements  |
| Energy analysis        | Consumption totals and load profiles |
| Environmental analysis | Estimated CO₂ emissions              |
| Anomaly detection      | Anomaly flags and scores             |
| Equipment analysis     | Health scores and operational status |
| Decision layer         | Recommended operating periods        |

## Architecture

The prototype separates data preparation from AI analysis and decision-making.

The AI layer consumes standardized measurements produced by the data layer rather than manipulating raw input directly.

A sensor-adapter interface is conceptually included so that the current simulated CSV input could later be replaced by physical sensor data without requiring major changes to downstream modules.

## Current Limitations

GridSense is a prototype and has several important limitations:

* **Simulated data only:** the system currently uses CSV-based simulated measurements rather than live industrial sensor streams.
* **Provisional sensor definitions:** sensor models, sampling rates, communication protocols, calibration procedures, and operating ranges have not been finalized.
* **Uncalibrated anomaly detection:** the Isolation Forest model uses provisional parameters and has not been validated against a large dataset of confirmed normal and faulty states.
* **Prototype health score:** equipment health scores are derived from anomaly analysis and are not validated failure probabilities.
* **Simplified scheduling:** the scheduling engine does not yet account for complete production constraints such as machine capacity, job dependencies, deadlines, or production demand.
* **Prototype storage:** SQLite is suitable for local demonstration, not continuous multi-site industrial deployment.
* **Emission-factor maintenance:** official grid emission factors may change between reporting years and must be updated.
* **Demonstration dashboard:** the current interface is not a complete industrial monitoring or regulatory ESG-reporting platform.

## Intended Future Development

Potential next steps include:

* integration with real sensor streams;
* equipment-specific validation thresholds;
* scalable time-series storage;
* calibration against real maintenance and failure records;
* richer production scheduling constraints;
* improved health estimation;
* production-grade reporting and monitoring.

## Status

**Prototype / proof of concept**

GridSense was built to demonstrate the feasibility of integrating energy monitoring, equipment analysis, carbon estimation, and scheduling support into a single workflow.
