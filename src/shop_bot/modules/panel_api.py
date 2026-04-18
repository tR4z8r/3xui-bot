import logging

from shop_bot.data_manager.database import get_host
from shop_bot.modules import xui_api

logger = logging.getLogger(__name__)


async def create_or_update_key_on_host(
    host_name: str,
    email: str,
    days_to_add: int | None = None,
    expiry_timestamp_ms: int | None = None,
):
    host = get_host(host_name)
    if not host:
        logger.error(f"panel_api: host '{host_name}' not found")
        return None

    panel_type = (host.get("panel_type") or "3xui").strip().lower()

    if panel_type == "marzban":
        raise NotImplementedError("Marzban support is not implemented yet")

    return await xui_api.create_or_update_key_on_host(
        host_name=host_name,
        email=email,
        days_to_add=days_to_add,
        expiry_timestamp_ms=expiry_timestamp_ms,
    )


async def get_key_details_from_host(key_data: dict):
    host_name = key_data.get("host_name")
    host = get_host(host_name)
    if not host:
        logger.error(f"panel_api: host '{host_name}' not found")
        return None

    panel_type = (host.get("panel_type") or "3xui").strip().lower()

    if panel_type == "marzban":
        raise NotImplementedError("Marzban support is not implemented yet")

    return await xui_api.get_key_details_from_host(key_data)


async def delete_client_on_host(host_name: str, email: str):
    host = get_host(host_name)
    if not host:
        logger.error(f"panel_api: host '{host_name}' not found")
        return False

    panel_type = (host.get("panel_type") or "3xui").strip().lower()

    if panel_type == "marzban":
        raise NotImplementedError("Marzban support is not implemented yet")

    return await xui_api.delete_client_on_host(host_name, email)