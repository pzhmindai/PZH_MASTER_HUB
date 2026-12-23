"""Minimal adapter contract shared by model and specialist-service connectors."""
from __future__ import annotations

from typing import Any, Protocol


class ProviderAdapter(Protocol):
    provider_id: str

    async def health_check(self) -> dict[str, Any]:
        """Return status and non-secret diagnostics; must not spend credits."""
        ...

    async def execute(self, capability: str, payload: dict[str, Any]) -> dict[str, Any]:
        """Execute one authorized operation and return normalized output/usage."""
        ...
