"""Capability router with ordered, policy-checked fallbacks."""
from __future__ import annotations

from .contracts import RouteDecision, RouteRequest
from .policy import evaluate_route
from .registry import ProviderRegistry


class CapabilityRouter:
    def __init__(self, registry: ProviderRegistry):
        self.registry = registry

    def route(self, request: RouteRequest) -> RouteDecision:
        if request.action_class.value != "read_only":
            return RouteDecision(
                selected=None,
                blocked_reason="approval required before this action can be routed",
            )

        candidates = [
            item for item in self.registry.candidates(request.capability)
            if item.provider_id not in request.excluded_providers
        ]
        eligible = []
        blocked_reasons = []
        for candidate in candidates:
            result = evaluate_route(request, candidate)
            if result.allowed:
                eligible.append(candidate)
            else:
                blocked_reasons.append(f"{candidate.provider_id}: {result.reason}")

        if not eligible:
            reason = "; ".join(blocked_reasons) or (
                f"no enabled provider route for capability: {request.capability}"
            )
            return RouteDecision(selected=None, blocked_reason=reason)

        return RouteDecision(selected=eligible[0], fallbacks=tuple(eligible[1:]))
