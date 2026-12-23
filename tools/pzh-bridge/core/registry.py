"""In-memory provider registry; persistence/config loading is added separately."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable

from .contracts import Provider, RouteCandidate


@dataclass
class ProviderRegistry:
    providers: dict[str, Provider] = field(default_factory=dict)
    routes: list[RouteCandidate] = field(default_factory=list)

    def register_provider(self, provider: Provider) -> None:
        if provider.id in self.providers:
            raise ValueError(f"provider already registered: {provider.id}")
        self.providers[provider.id] = provider

    def register_route(self, route: RouteCandidate) -> None:
        if route.provider_id not in self.providers:
            raise KeyError(f"unknown provider: {route.provider_id}")
        if not route.model.strip() or not route.capability.strip():
            raise ValueError("route model and capability are required")
        self.routes.append(route)

    def candidates(self, capability: str) -> tuple[RouteCandidate, ...]:
        eligible = [
            route for route in self.routes
            if route.capability == capability
            and self.providers.get(route.provider_id) is not None
            and self.providers[route.provider_id].enabled
            and capability in self.providers[route.provider_id].capabilities
        ]
        return tuple(sorted(
            eligible,
            key=lambda item: (item.priority, self.providers[item.provider_id].priority, item.provider_id)
        ))

    @classmethod
    def from_items(
        cls, providers: Iterable[Provider], routes: Iterable[RouteCandidate]
    ) -> "ProviderRegistry":
        registry = cls()
        for provider in providers:
            registry.register_provider(provider)
        for route in routes:
            registry.register_route(route)
        return registry
