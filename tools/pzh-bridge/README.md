# PZH Bridge — provider-neutral orchestration foundation

PZH Bridge is designed to keep multiple AI providers and specialist tools ready as interchangeable routes. It is not tied to Zharf, Claude, Hoosha, Manus or any single vendor.

## Current repository structure

- core/contracts.py: shared contracts for tasks, providers, routes and action classes.
- core/registry.py: provider and route registry.
- core/router.py: capability-first selection with ordered fallbacks.
- core/policy.py: fail-closed approval and budget preflight.
- core/health.py: normalized health-state primitives.
- adapters/base.py: common adapter protocol.
- config/providers.yaml: provider catalog; no secrets.
- config/capabilities.yaml: capability catalog.
- config/projects.yaml: project registry template.
- config/policies.yaml: approval, retry and budget defaults.
- tests/test_routing_core.py: initial routing-policy tests.

## Provider catalog

The initial catalog has slots for Zharf, Hoosha, OpenDesign, Z.AI, Manus, OpenAI, Anthropic, Gemini, Ollama and two additional compatible gateways. They are all disabled until their exact connection method, account access, price, capabilities and health checks are verified.

A listed provider is NOT a connected provider. Credentials must be stored locally and never committed to GitHub or pasted into ChatGPT. A health check must not trigger paid generation or consume credits.

## Routing behavior

1. A task requests a capability, not a brand.
2. The registry lists enabled providers that advertise that capability.
3. The router filters routes by policy and known cost.
4. It returns one selected route plus ordered fallbacks.
5. If no safe route exists, the task pauses with a reason.
6. Non-read-only actions require owner approval; unknown cost blocks paid routing by default.

## Important implementation limits

This is the first modular foundation, not yet a live multi-provider service. The current Telegram bootstrap remains a separate prototype and has not yet been migrated onto this core. Persistent task state, queueing, live health probes, circuit breakers, provider-specific adapters and laptop installation remain future work. Tests have been authored but are not yet reported as executed.

See ARCHITECTURE.md and STATUS.md.