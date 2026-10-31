"""Synchronise Area labels to devices and entities."""

from __future__ import annotations

import logging

from homeassistant.core import HomeAssistant, callback
from homeassistant.config_entries import ConfigEntry
from homeassistant.helpers import area_registry as ar
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er

from .const import DOMAIN

_LOGGER = logging.getLogger(__name__)


async def async_setup(hass: HomeAssistant, config: dict) -> bool:
    """Set up from YAML (not used)."""
    return True


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up the synchroniser."""
    area_registry = ar.async_get(hass)
    device_registry = dr.async_get(hass)
    entity_registry = er.async_get(hass)

    @callback
    def sync_labels(event=None) -> None:
        """Copy each area's labels to its devices and entities."""
        areas = {area.id: area for area in area_registry.async_list_areas()}
        changed_devices = 0
        changed_entities = 0

        # Labels on an Area are copied to devices assigned to that Area.
        for device in list(device_registry.devices.values()):
            area_id = dr.async_get_effective_area_id(hass, device)
            area = areas.get(area_id)
            if area is None or not area.labels:
                continue

            new_labels = set(device.labels) | set(area.labels)
            if new_labels != set(device.labels):
                device_registry.async_update_device(device.id, labels=new_labels)
                changed_devices += 1

        # Labels on an Area are copied to entities assigned directly to it,
        # or inherited from their device's Area.
        for entity in list(entity_registry.entities.values()):
            area_id = er.async_get_effective_area_id(hass, entity)
            area = areas.get(area_id)
            if area is None or not area.labels:
                continue

            new_labels = set(entity.labels) | set(area.labels)
            if new_labels != set(entity.labels):
                entity_registry.async_update_entity(entity.entity_id, labels=new_labels)
                changed_entities += 1

        if changed_devices or changed_entities:
            _LOGGER.info(
                "Area Label Sync updated labels on %s devices and %s entities",
                changed_devices,
                changed_entities,
            )

    # Run once after registries are loaded, then react to registry changes.
    entry.async_on_unload(
        hass.bus.async_listen(ar.EVENT_AREA_REGISTRY_UPDATED, sync_labels)
    )
    entry.async_on_unload(
        hass.bus.async_listen(dr.EVENT_DEVICE_REGISTRY_UPDATED, sync_labels)
    )
    entry.async_on_unload(
        hass.bus.async_listen(er.EVENT_ENTITY_REGISTRY_UPDATED, sync_labels)
    )

    # Registry data is available by the time a config entry is set up.
    sync_labels()
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload the integration."""
    return True
