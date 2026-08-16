from dataclasses import dataclass
from datetime import datetime


@dataclass
class Measurement:
    timestamp: datetime
    sensor_id: str
    equipment_id: str

    energy_kwh: float
    power_kw: float | None

    vibration_mm_s: float | None
    temperature_c: float | None
    pressure_bar: float | None
    operating_hours: float | None