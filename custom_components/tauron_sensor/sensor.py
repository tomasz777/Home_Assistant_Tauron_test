"""Platforma sensorów dla integracji Tauron."""
from datetime import timedelta
import logging
from typing import Any, Dict, Optional

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorStateClass,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_USERNAME, CONF_PASSWORD
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.typing import StateType
from homeassistant.helpers.update_coordinator import (
    CoordinatorEntity,
    DataUpdateCoordinator,
    UpdateFailed,
)

from .const import DOMAIN, SENSOR_TYPES
from .tauron_api import TauronAPI

_LOGGER = logging.getLogger(__name__)
SCAN_INTERVAL = timedelta(minutes=15)

async def async_setup_entry(
    hass: HomeAssistant,
    config_entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Skonfiguruj sensory Tauron na podstawie wpisu konfiguracyjnego."""
    username = config_entry.data[CONF_USERNAME]
    password = config_entry.data[CONF_PASSWORD]

    api = TauronAPI(username, password)

    async def async_update_data():
        """Pobierz dane z API."""
        try:
            data = await hass.async_add_executor_job(api.get_sensors_data)
            if not data:
                raise UpdateFailed("Nie udało się pobrać danych z API Tauron")
            return data
        except Exception as err:
            raise UpdateFailed(f"Błąd podczas pobierania danych: {err}")

    coordinator = DataUpdateCoordinator(
        hass,
        _LOGGER,
        name="Tauron Energy Data",
        update_method=async_update_data,
        update_interval=SCAN_INTERVAL,
    )

    # Pierwsze pobranie danych
    await coordinator.async_config_entry_first_refresh()

    entities = []
    for sensor_type in SENSOR_TYPES:
        entities.append(TauronSensor(coordinator, config_entry, sensor_type))

    async_add_entities(entities)

class TauronSensor(CoordinatorEntity, SensorEntity):
    """Reprezentacja sensora Tauron."""

    def __init__(
        self,
        coordinator: DataUpdateCoordinator,
        config_entry: ConfigEntry,
        sensor_type: str,
    ) -> None:
        """Zainicjuj sensor."""
        super().__init__(coordinator)
        self.sensor_type = sensor_type
        self._attr_name = SENSOR_TYPES[sensor_type]["name"]
        self._attr_native_unit_of_measurement = SENSOR_TYPES[sensor_type]["unit"]
        self._attr_icon = SENSOR_TYPES[sensor_type]["icon"]
        self._attr_unique_id = f"tauron_{config_entry.entry_id}_{sensor_type}"

        # Ustaw device_class dla sensorów energii
        if SENSOR_TYPES[sensor_type].get("device_class"):
            self._attr_device_class = SENSOR_TYPES[sensor_type]["device_class"]

        # Ustaw state_class tylko dla sensorów liczbowych
        if SENSOR_TYPES[sensor_type].get("state_class"):
            self._attr_state_class = SENSOR_TYPES[sensor_type]["state_class"]

        # Informacje o urządzeniu - grupuje wszystkie sensory razem
        self._attr_device_info = {
            "identifiers": {(DOMAIN, config_entry.entry_id)},
            "name": f"Tauron eLicznik ({config_entry.data[CONF_USERNAME]})",
            "manufacturer": "Tauron",
            "model": "eLicznik",
            "entry_type": "service",
        }

    @property
    def native_value(self) -> StateType:
        """Zwróć wartość sensora."""
        if self.coordinator.data and self.sensor_type in self.coordinator.data:
            return self.coordinator.data[self.sensor_type]["state"]
        return None
