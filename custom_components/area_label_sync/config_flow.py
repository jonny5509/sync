"""Config flow for Area Label Sync."""

from __future__ import annotations

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.core import HomeAssistant

from .const import DOMAIN


class AreaLabelSyncConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Set up Area Label Sync."""

    VERSION = 1

    async def async_step_user(self, user_input: dict | None = None):
        """Create the single integration entry."""
        await self.async_set_unique_id(DOMAIN)
        self._abort_if_unique_id_configured()

        if user_input is not None:
            return self.async_create_entry(title="Area Label Sync", data={})

        return self.async_show_form(step_id="user", data_schema=vol.Schema({}))
