"""Unit tests for extension status messages."""

from unittest.mock import AsyncMock
from unittest.mock import MagicMock
from unittest.mock import patch

import pytest

from postgres_mcp.sql.extension_utils import ExtensionStatus
from postgres_mcp.sql.extension_utils import check_hypopg_installation_status


@pytest.mark.asyncio
async def test_hypopg_missing_hint_names_execute_sql_and_restricted_limits():
    """Agents must be told the real tool name and that restricted mode cannot install hypopg."""
    driver = MagicMock()
    status = ExtensionStatus(
        is_installed=False,
        is_available=True,
        name="hypopg",
        message="",
        default_version="1.4",
    )
    with patch("postgres_mcp.sql.extension_utils.check_extension", AsyncMock(return_value=status)):
        ok, message = await check_hypopg_installation_status(driver, message_type="markdown")
    assert ok is False
    assert "execute_sql" in message
    assert "execute_query" not in message
    assert "unrestricted" in message
    assert "read-only" in message
