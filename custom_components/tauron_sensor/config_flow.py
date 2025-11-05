"""Config flow dla integracji Tauron."""
import voluptuous as vol
from homeassistant import config_entries
from homeassistant.const import CONF_USERNAME, CONF_PASSWORD
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResult
import homeassistant.helpers.config_validation as cv

from .const import DOMAIN
from .tauron_api import TauronAPI

class TauronConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Obsługa config flow dla Tauron."""

    VERSION = 1

    async def async_step_user(self, user_input=None) -> FlowResult:
        """Obsługa kroku wprowadzania danych przez użytkownika."""
        errors = {}

        if user_input is not None:
            # Sprawdź czy integracja z tym loginem już istnieje
            await self.async_set_unique_id(user_input[CONF_USERNAME])
            self._abort_if_unique_id_configured()

            # Sprawdź poprawność danych logowania
            api = TauronAPI(user_input[CONF_USERNAME], user_input[CONF_PASSWORD])

            try:
                login_result = await self.hass.async_add_executor_job(api.login)
                if login_result:
                    return self.async_create_entry(
                        title=f"Tauron ({user_input[CONF_USERNAME]})",
                        data=user_input,
                    )
                else:
                    errors["base"] = "invalid_auth"
            except ConnectionError:
                errors["base"] = "cannot_connect"
            except TimeoutError:
                errors["base"] = "cannot_connect"
            except Exception:
                errors["base"] = "unknown"

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema({
                vol.Required(CONF_USERNAME): str,
                vol.Required(CONF_PASSWORD): str,
            }),
            errors=errors,
        )
