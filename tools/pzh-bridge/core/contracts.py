"""Canonical, provider-neutral contracts for PZH Bridge.

This module intentionally contains no provider SDK imports or network calls.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class ActionClass(str, Enum):
    READ_ONLY = "read_only"
    LOCAL_WRITE = "local_write"
    EXTERNAL_WRITE = "external_write"
    PRODUCTION_CHANGE = "production_change"
    FINANCIAL_OR_IRREVERSIBLE = "financial_or_irreversible"


class TaskStatus(str, Enum):
    QUEUED = "queued"
    READY = "ready"
    RUNNING = "running"
    WAITING_APPROVAL = "waiting_approval"
    RETRYING = "retrying"
    REVIEWING = "reviewing"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELLED = "cancelled"
    PAUSED = "paused"


@dataclass(frozen=True)
class Provider:
    id: str
    adapter: str
    enabled: bool = False
    capabilities: tuple[str, ...] = ()
    priority: int = 100
    credential_env: str | None = None
    endpoint_env: str | None = None
    region_allowlist: tuple[str, ...] = ()
    notes: str = ""


@dataclass(frozen=True)
class RouteCandidate:
    provider_id: str
    model: str
    capability: str
    priority: int = 100
    estimated_cost: float | None = None
    currency: str = "USD"
    requires_network: bool = True


@dataclass(frozen=True)
class RouteRequest:
    capability: str
    project_id: str
    action_class: ActionClass = ActionClass.READ_ONLY
    region: str | None = None
    max_cost: float | None = None
    require_known_cost: bool = True
    excluded_providers: tuple[str, ...] = ()


@dataclass(frozen=True)
class RouteDecision:
    selected: RouteCandidate | None
    fallbacks: tuple[RouteCandidate, ...] = ()
    blocked_reason: str | None = None


@dataclass
class Task:
    task_id: str
    project_id: str
    goal: str
    capability: str
    acceptance_criteria: list[str] = field(default_factory=list)
    status: TaskStatus = TaskStatus.QUEUED
    attempts: int = 0
    selected_provider: str | None = None
    artifacts: list[str] = field(default_factory=list)
    audit_events: list[dict[str, Any]] = field(default_factory=list)
