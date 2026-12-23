"""Fail-closed approval and budget checks."""
from __future__ import annotations

from dataclasses import dataclass

from .contracts import ActionClass, RouteCandidate, RouteRequest


@dataclass(frozen=True)
class PolicyResult:
    allowed: bool
    requires_approval: bool
    reason: str


APPROVAL_REQUIRED = {
    ActionClass.LOCAL_WRITE,
    ActionClass.EXTERNAL_WRITE,
    ActionClass.PRODUCTION_CHANGE,
    ActionClass.FINANCIAL_OR_IRREVERSIBLE,
}


def evaluate_route(request: RouteRequest, candidate: RouteCandidate) -> PolicyResult:
    if request.action_class in APPROVAL_REQUIRED:
        return PolicyResult(False, True, "action requires owner approval before execution")
    if request.require_known_cost and candidate.estimated_cost is None:
        return PolicyResult(False, False, "unknown cost: paid route blocked")
    if request.max_cost is not None:
        if candidate.estimated_cost is None:
            return PolicyResult(False, False, "cannot prove route is within budget")
        if candidate.estimated_cost > request.max_cost:
            return PolicyResult(False, False, "route exceeds task budget")
    return PolicyResult(True, False, "route passes configured preflight policy")
