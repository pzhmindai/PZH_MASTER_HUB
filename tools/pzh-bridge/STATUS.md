# PZH Bridge status

## Architecture and foundation
- [x] Provider-neutral target architecture documented.
- [x] Canonical task, provider, route, action-class and status contracts added.
- [x] In-memory provider registry and capability-first ordered router added.
- [x] Fail-closed route policy added: unknown cost and over-budget routes are blocked.
- [x] Non-read-only actions are blocked from automatic routing pending owner approval.
- [x] Provider health snapshot primitives and a common adapter protocol added.
- [x] Configuration catalogs added for providers, capabilities, projects and safety policies.
- [x] Initial mock-oriented routing tests authored.
- [ ] Automated tests executed and results recorded.
- [ ] Persistent task state, queue, retry/circuit-breaker runtime implemented.
- [ ] Live health probes and provider adapters implemented.
- [ ] Credentials configured locally and provider connections live-verified.

## Provider catalog state
Catalog entries exist for Zharf, Polajeh, Novin Cloud AI, Dothoosh, Hoosha, OpenDesign, Z.AI, Manus, OpenAI, Anthropic, Gemini and Ollama.
All entries are intentionally disabled. A catalog entry is not a live connection. No credentials were added and no paid API calls were made.
Provider-specific endpoint formats, account entitlement, regional availability, capabilities and pricing must be verified before enabling each adapter.

## Existing bootstrap prototype
- [x] Telegram polling with numeric user allowlist and private-chat restriction.
- [x] Owner-chat check for approve/reject commands.
- [x] Existing workspace files are not overwritten by approved proposals.
- [x] Duplicate paths and replacement of an already-pending proposal are blocked.
- [x] Windows setup and launch helper scripts added.
- [x] Proposed local file writes require explicit Telegram approval.
- [x] Workspace path validation; .env and key files blocked.
- [x] Shell execution, Git push and deployments deliberately disabled.
- [ ] Existing prototype tests executed.
- [ ] Install on user's Windows laptop.
- [ ] Add API keys and Telegram token securely on that laptop.

## Safety and verification
- No live provider API request has been made.
- No paid credits have been consumed.
- No credentials are included in GitHub.
- No provider is marked connected or healthy without a successful live check.
- No deployment or production change has been made.

Branch: feat/pzh-bridge-zharf
Repository: pzhmindai/PZH_MASTER_HUB
