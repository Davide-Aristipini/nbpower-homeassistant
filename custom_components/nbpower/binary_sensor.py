"""Connectivity and device-reported errors from the latest validated heartbeat."""
from homeassistant.components.binary_sensor import BinarySensorEntity, BinarySensorDeviceClass
from homeassistant.helpers.entity import EntityCategory
from .const import DOMAIN
from .entity import NBPowerEntity


async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([NBPowerConnection(coordinator), NBPowerProblem(coordinator)])


class NBPowerConnection(NBPowerEntity, BinarySensorEntity):
    _attr_name = 'Connection'
    _attr_device_class = BinarySensorDeviceClass.CONNECTIVITY
    _attr_entity_category = EntityCategory.DIAGNOSTIC

    def __init__(self, coordinator):
        super().__init__(coordinator, 'connection')

    @property
    def available(self):
        return True

    @property
    def is_on(self):
        return self.coordinator.last_update_success


class NBPowerProblem(NBPowerEntity, BinarySensorEntity):
    """Keep communication errors separate from a charger reporting a fault."""

    _attr_name = 'Charger problem'
    _attr_device_class = BinarySensorDeviceClass.PROBLEM
    _attr_entity_category = EntityCategory.DIAGNOSTIC

    def __init__(self, coordinator):
        super().__init__(coordinator, 'charger_problem')

    @property
    def is_on(self):
        code = self.coordinator.data.get('error_code')
        return None if code is None else code != 0

    @property
    def extra_state_attributes(self):
        return {'error_code': self.coordinator.data.get('error_code')}
