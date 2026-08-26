# GridSense
1) Prototype objectives
- The prototype demonstrates an end-to-end electricity management pipeline that transforms simulated industrial sensor data into operational and environmental insights.
2) Prototype architecture
- The prototype follows a modular data-pipeline architecture:

3) Data ingestion, standardization and validation
- The prototype currently uses simulated CSV data as its input source because physical sensor specifications and communication protocols have not yet been finalized.
- Each incoming record is converted into a standardized measurement structure containing:

| Field    |  Description        |
| -------- | -------- | 
| timestamp    | Time at which the measurement was recorded   | 
| sensor_id    | Identifier of the sensor providing the measurement   |
| equipment_id    | Equipment associated with the measurement   |
| energy_kwh    | Energy consumed during the represented measurement interval   |
| power_kw    | Instantaneous/interval electrical power   |
| vibration_mm_s    | Measured vibration level  |
| temperature_c    | Equipment temperature   |
| pressure_bar    | Equipment pressure   |
|operating_hours    | Operating-hour information   |
- The ingestion pipeline performs basic parsing and validation before data is inserted into the database.
- Validation currently includes checks such as:
  - malformed timestamps or numeric values;
  - negative energy or power values;
  - energy values exceeding the provisional prototype range;
  - missing optional measurements.
- Invalid records are excluded from downstream processing rather than being passed to the AI models.
- The validation thresholds are provisional and will need to be replaced by equipment-specific operating limits once actual equipment specifications and sensor characteristics become available.
4. Data storage
- Validated measurements are stored in an SQLite database for the prototype.
- The main measurements table contains time-series measurements associated with individual pieces of equipment.
- In the prototype, energy_kwh represents the amount of electrical energy consumed during each measurement interval, rather than a cumulative electricity-meter reading. Therefore, interval values may be summed to estimate total energy consumption over a selected period. In a production deployment, the meaning of this field will be determined by the specifications and output format of the physical meter or sensor.
5. Carbon emission calculation
- The prototype estimates electricity-related emissions using:
  ECO2​​=Eelectricity​×EF
- where:
  - Eelectricity​ = electricity consumption in MWh;
  - EF = grid emission factor in tCO₂/MWh;
  - ECO2​​ = estimated emissions in tCO₂.
- The prototype converts stored energy measurements from kWh to MWh before applying the selected grid emission factor.





