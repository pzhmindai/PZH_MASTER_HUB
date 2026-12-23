import unittest

from core.contracts import ActionClass, Provider, RouteCandidate, RouteRequest
from core.policy import evaluate_route
from core.registry import ProviderRegistry
from core.router import CapabilityRouter


class RoutingCoreTests(unittest.TestCase):
    def setUp(self):
        providers = [
            Provider("primary", "mock", True, ("reasoning",), priority=1),
            Provider("backup", "mock", True, ("reasoning",), priority=2),
            Provider("disabled", "mock", False, ("reasoning",), priority=0),
        ]
        routes = [
            RouteCandidate("primary", "model-a", "reasoning", priority=1, estimated_cost=0.01),
            RouteCandidate("backup", "model-b", "reasoning", priority=2, estimated_cost=0.02),
            RouteCandidate("disabled", "model-c", "reasoning", priority=0, estimated_cost=0.001),
        ]
        self.router = CapabilityRouter(ProviderRegistry.from_items(providers, routes))

    def test_primary_and_fallback_are_ordered(self):
        decision = self.router.route(RouteRequest("reasoning", "pzh-mind", max_cost=0.05))
        self.assertEqual(decision.selected.provider_id, "primary")
        self.assertEqual([x.provider_id for x in decision.fallbacks], ["backup"])

    def test_disabled_provider_is_not_selected(self):
        decision = self.router.route(RouteRequest("reasoning", "pzh-mind", max_cost=0.05))
        self.assertNotIn("disabled", [decision.selected.provider_id] + [x.provider_id for x in decision.fallbacks])

    def test_unknown_cost_fails_closed(self):
        candidate = RouteCandidate("primary", "model-a", "reasoning", estimated_cost=None)
        result = evaluate_route(RouteRequest("reasoning", "pzh-mind"), candidate)
        self.assertFalse(result.allowed)

    def test_budget_exceeded_is_blocked(self):
        decision = self.router.route(RouteRequest("reasoning", "pzh-mind", max_cost=0.005))
        self.assertIsNone(decision.selected)

    def test_external_write_never_auto_routes(self):
        decision = self.router.route(RouteRequest(
            "reasoning", "pzh-mind", action_class=ActionClass.EXTERNAL_WRITE
        ))
        self.assertIsNone(decision.selected)
        self.assertIn("approval", decision.blocked_reason)


if __name__ == "__main__":
    unittest.main()
