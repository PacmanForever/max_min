"""Test configuration."""

import habluetooth.util as habluetooth_util
import pytest
from homeassistant.components import http


if not hasattr(habluetooth_util, "recover_adapter"):
    def _recover_adapter(*_args, **_kwargs):
        raise RuntimeError("Unexpected call to the removed recover_adapter API")

    habluetooth_util.recover_adapter = _recover_adapter


if not hasattr(http, "start_http_server_and_save_config"):
    async def start_http_server_and_save_config(*args, **kwargs):
        """Compatibility shim for newer Home Assistant test environments."""

    http.start_http_server_and_save_config = start_http_server_and_save_config


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations):
    """Enable custom integrations."""
    yield


@pytest.fixture(autouse=True)
def enable_event_loop_debug():
    """Override plugin fixture to keep setup compatible with sync tests."""
    yield


@pytest.fixture(autouse=True)
def configure_event_loop():
    """Override plugin fixture to keep setup compatible with sync tests."""
    yield
