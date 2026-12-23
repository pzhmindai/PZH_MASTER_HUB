"""Provider health state primitives; actual probes belong to provider adapters."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum


class HealthState(str, Enum):
    UNKNOWN = "unknown"
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNAVAILABLE = "unavailable"
    DISABLED = "disabled"


@dataclass(frozen=True)
class HealthSnapshot:
    provider_id: str
    state: HealthState
    checked_at: str
    latency_ms: int | None = None
    detail: str = ""


def snapshot(
    provider_id: str,
    state: HealthState,
    latency_ms: int | None = None,
    detail: str = "",
) -> HealthSnapshot:
    return HealthSnapshot(
        provider_id=provider_id,
        state=state,
        checked_at=datetime.now(timezone.utc).isoformat(),
        latency_ms=latency_ms,
        detail=detail,
    )
