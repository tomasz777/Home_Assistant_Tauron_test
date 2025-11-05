"""Stałe dla integracji Tauron."""
from homeassistant.components.sensor import SensorDeviceClass, SensorStateClass

DOMAIN = "tauron_sensor"

# Identyfikatory sensorów
SENSOR_TYPES = {
    "total_daily_consumption": {
        "name": "Dzienne zużycie energii",
        "unit": "kWh",
        "icon": "mdi:flash",
        "device_class": SensorDeviceClass.ENERGY,
        "state_class": SensorStateClass.TOTAL_INCREASING,
    },
    "total_daily_production": {
        "name": "Dzienna produkcja energii",
        "unit": "kWh",
        "icon": "mdi:solar-power",
        "device_class": SensorDeviceClass.ENERGY,
        "state_class": SensorStateClass.TOTAL_INCREASING,
    },
    "energy_balance": {
        "name": "Bilans energii",
        "unit": "kWh",
        "icon": "mdi:scale-balance",
        "device_class": SensorDeviceClass.ENERGY,
        "state_class": SensorStateClass.MEASUREMENT,
    },
    "energy_returned": {
        "name": "Energia możliwa do odebrania",
        "unit": "kWh",
        "icon": "mdi:battery-positive",
        "device_class": SensorDeviceClass.ENERGY,
        "state_class": SensorStateClass.TOTAL,
    },
    "energy_stored": {
        "name": "Energia magazynowana",
        "unit": "kWh",
        "icon": "mdi:battery",
        "device_class": SensorDeviceClass.ENERGY,
        "state_class": SensorStateClass.TOTAL,
    },
    "average_hourly_consumption": {
        "name": "Średnie godzinowe zużycie energii",
        "unit": "kWh",
        "icon": "mdi:chart-line",
        "device_class": SensorDeviceClass.ENERGY,
        "state_class": SensorStateClass.MEASUREMENT,
    },
    "average_hourly_production": {
        "name": "Średnia godzinowa produkcja energii",
        "unit": "kWh",
        "icon": "mdi:chart-line",
        "device_class": SensorDeviceClass.ENERGY,
        "state_class": SensorStateClass.MEASUREMENT,
    },
    "peak_consumption": {
        "name": "Szczytowe zużycie energii",
        "unit": "kWh",
        "icon": "mdi:flash-alert",
        "device_class": SensorDeviceClass.ENERGY,
        "state_class": SensorStateClass.MEASUREMENT,
    },
    "peak_production": {
        "name": "Szczytowa produkcja energii",
        "unit": "kWh",
        "icon": "mdi:solar-power-variant",
        "device_class": SensorDeviceClass.ENERGY,
        "state_class": SensorStateClass.MEASUREMENT,
    },
    "peak_consumption_hour": {
        "name": "Godzina szczytowego zużycia",
        "unit": None,
        "icon": "mdi:clock",
        # Brak device_class i state_class dla sensorów tekstowych
    },
    "peak_production_hour": {
        "name": "Godzina szczytowej produkcji",
        "unit": None,
        "icon": "mdi:clock",
        # Brak device_class i state_class dla sensorów tekstowych
    },
}
