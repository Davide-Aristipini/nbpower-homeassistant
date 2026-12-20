"""Home Assistant lifecycle with a synthetic charger and no network traffic."""
import time
from unittest.mock import patch

import pytest
from homeassistant.config_entries import ConfigEntryState
from homeassistant.helpers import entity_registry as er
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.nbpower.const import DOMAIN


def heartbeat(error=0):
    charge = [3, 68, 255, 90, 255, error, 0, 0, 1, 0, 0, 0, 0, 0, 0, 255, 1]
    raw = [4, 15, 0, 0, 0, 5, 1, 1, 45, 31, 1, 19, 49, 1, *charge,
           10, 8, 1, 8, 207, 0, 215, 18, 240, 0, 3]
    return {"activeTime": int(time.time() * 1000), "heartDB": {"data": raw}}


@pytest.mark.asyncio
async def test_monitor_fault_recovery_and_unload(hass, enable_custom_integrations):
    entry = MockConfigEntry(
        domain=DOMAIN, title="Test charger", unique_id="demo",
        data={"imei": "demo", "access_token": "fixture", "user_server": None},
    )
    entry.add_to_hass(hass)
    with patch("custom_components.nbpower.coordinator.NBPowerClient.status",
               return_value=heartbeat()) as status:
        assert await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done()
        assert entry.state is ConfigEntryState.LOADED
        coordinator = hass.data[DOMAIN][entry.entry_id]
        assert not coordinator.controls_enabled
        assert coordinator._management_task is None
        entities = er.async_entries_for_config_entry(er.async_get(hass), entry.entry_id)
        assert all(entity.domain in {"binary_sensor", "sensor"} for entity in entities)
        ids = {e.unique_id: e.entity_id for e in entities}

        def state(key):
            return hass.states.get(ids[f"demo_{key}"]).state

        assert state("connection") == "on"
        assert state("charger_problem") == "off"
        assert float(state("power")) == 4848
        status.return_value = heartbeat(7)
        await coordinator.async_refresh()
        assert state("charger_problem") == "on"
        assert state("error_code") == "7"
        status.return_value = {**heartbeat(), "activeTime": 1000000}
        await coordinator.async_refresh()
        assert state("connection") == "off"
        assert state("charger_problem") == state("power") == "unavailable"
        status.return_value = heartbeat()
        await coordinator.async_refresh()
        assert state("connection") == "on"
        assert state("charger_problem") == "off"
        assert await hass.config_entries.async_unload(entry.entry_id)
        await hass.async_block_till_done()
        assert entry.entry_id not in hass.data[DOMAIN]
