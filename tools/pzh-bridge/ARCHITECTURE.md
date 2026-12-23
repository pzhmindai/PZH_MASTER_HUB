# PZH Bridge — Target Architecture

## 1. Product definition

PZH Bridge is the execution and orchestration layer for the PZH command center. It is not a Claude connector and it is not a single-provider bot. It coordinates multiple AI models, tools, services, and local runtimes through capability-based routing.

The live ChatGPT application conversation is not directly embedded in this service. The Bridge's supervisor/planner is an independently configured model endpoint. The PZH command interface (initially Telegram) sends tasks to the Bridge and receives status, approvals, and results.

## 2. Core design rules

1. Provider-neutral core: business logic must not depend on a specific model vendor or API format.
2. Capability-first routing: choose a model/tool by task requirements, not by brand name.
3. Multiple providers per capability: allow primary, secondary, and local fallback candidates.
4. Adapter isolation: each provider integration implements a common contract and owns its API-specific mapping.
5. Configuration-driven catalog: providers, models, tools, capabilities, limits, regions, and availability are data/configuration, not hard-coded branches.
6. Project isolation: every task belongs to a PZH project and workspace with explicit access boundaries.
7. Approval gates: billable calls, top-ups, external messages, publishing, production deploys, destructive changes, account changes, and real trades require explicit owner approval.
8. Observable execution: every task has an ID, plan, selected capability/provider/model, status, usage/cost if returned, retries, approvals, artifacts, and review result.
9. Resilience: timeouts, bounded retries, circuit breakers, fallback routing, queueing, and resumable task state.
10. Secret hygiene: credentials remain in local secret storage or environment variables; never in Git, task prompts, logs, or ChatGPT messages.
11. Evidence-based status: never mark a test, integration, deployment, or provider as verified unless an actual check succeeded.
12. Human override: owner can pause, cancel, approve, reject, or reroute a task.

## 3. Layered architecture

### A. Command and experience layer
- Mobile-first command interface: Telegram first, web/mobile dashboard later.
- Commands: create task, inspect status, approve/reject action, pause/cancel, retry, choose project, inspect artifact.
- Authentication and allowlist; private-chat control for the first release.

### B. Orchestration layer
- Task intake and normalization.
- Project/context resolver.
- Planner: decomposes goals into typed steps and dependencies.
- Policy engine: checks permissions, budgets, data boundaries, and approval requirements.
- Scheduler and queue: priorities, concurrency limits, retries, backoff, cancellation, resume.
- Router: selects model/tool providers by capability and policy.
- Reviewer: validates outputs against task acceptance criteria; can request bounded revisions.
- Result assembler: stores artifacts and returns concise status reports.

### C. Capability and routing layer

Capabilities are declared independently of providers, including:
- reasoning/planning and structured decision support;
- code generation, code review, debugging, tests, repository operations;
- web research and source verification;
- document, spreadsheet, data, and analytics work;
- image generation/editing;
- video generation/editing;
- speech, transcription, text-to-speech, and audio;
- design, presentation, and content production;
- browser/computer interaction and workflow automation;
- marketing, SEO/GEO, social publishing and analytics;
- project management and business operations.

A task step declares required capability, quality target, latency class, data sensitivity, budget ceiling, region/access constraints, and whether human approval is required. The router returns an eligible provider/model/tool plus the reason for selection and fallback candidates.

### D. Provider adapter layer

Adapters normalize provider-specific APIs behind common interfaces. Initial adapter families:
- OpenAI-compatible model APIs (Zharf and other compatible gateways);
- Anthropic Messages-compatible APIs;
- Google/Gemini-compatible APIs where supported;
- local model runtimes such as Ollama;
- dedicated image/video/audio generation services;
- search/browser and specialist SaaS tools;
- GitHub, Cloudflare, storage, messaging, and analytics connectors.

Zharf is one provider gateway/route among several. It must not become a hard dependency or the only execution path. A gateway may expose models from multiple vendors, but actual availability, account entitlement, API compatibility, and cost must be verified per model.

### E. Tool and connector layer

Model calls and tools are different resource types. A model does not automatically have browser, GitHub, file-system, image, video, or deployment access. Tools have explicit schemas, permissions, scopes, and side-effect classifications.

### F. State, memory, and artifact layer

- Task database: durable state, step graph, retries, approvals, usage, and audit trail.
- Project registry: project-specific instructions, repositories, workspaces, and access policy.
- Knowledge/context retrieval: approved project files and relevant history only.
- Artifact store: generated code, documents, media, reports, and review outputs.
- Logs: redacted operational events; never raw secrets.

## 4. Routing policy

For each step:
1. Determine the capability and constraints.
2. Filter candidates by capability, enabled status, access/region constraints, data policy, and required tool support.
3. Rank eligible candidates using quality evidence, task fit, reliability, latency, and total cost.
4. Select the best eligible candidate under the step budget.
5. If it fails, apply bounded retry and then the next eligible fallback.
6. Record actual provider/model, response status, usage/cost when supplied, and fallback reason.
7. If no eligible candidate exists, pause and report the missing capability or access requirement; do not silently substitute.

No provider should be preferred merely because it is already integrated. Do not promise sanctions avoidance or uninterrupted access; multi-provider routing reduces single-provider dependence but cannot guarantee account continuity.

## 5. Approval and budget model

Actions are classified:
- read-only: inspect/search/read; permitted within configured scope.
- local-write: create or edit files in an approved project workspace; owner approval required initially.
- external-write: GitHub changes, SaaS updates, customer messages, social posts; explicit approval.
- production-change: deploy, DNS, production configuration; explicit approval.
- financial-or-irreversible: purchases, top-ups, deletion, account/security changes, real trades; explicit approval and separate confirmation.

Every paid model/tool call must have a configurable per-task and per-period budget. If price or expected usage is unknown, pause before the call. No automatic top-up.

## 6. Canonical task contract

Each task should carry:
- task_id, project_id, created_by, created_at;
- goal, acceptance_criteria, priority, deadline;
- context_refs, workspace_scope, repository_scope;
- steps[] with step_id, depends_on[], capability, input, constraints;
- policy: data sensitivity, permitted action classes, budget ceiling, approval rules;
- status, current_step, attempts, selected_route;
- approvals[], artifacts[], review, usage, audit_events[].

Task and step states: queued, planning, ready, running, waiting_approval, retrying, reviewing, succeeded, failed, cancelled, paused.

## 7. Suggested repository structure

\`\`\`text
pzh-bridge/
  bridge.py                  # temporary bootstrap/entry point only
  config/
    providers.yaml           # provider endpoints and enabled adapter families (no secrets)
    capabilities.yaml        # capability definitions and routing policy
    projects.yaml            # project registry and workspace boundaries
    policies.yaml            # approval and budget rules
  core/
    contracts.py             # canonical task, step, provider, tool contracts
    orchestrator.py          # task lifecycle and dependency execution
    planner.py               # plan creation
    router.py                # capability-based route selection and fallback
    policy.py                # permission and approval evaluation
    scheduler.py             # queue, retry, timeout, cancellation
    reviewer.py              # acceptance criteria and output review
  adapters/
    models/
      openai_compatible.py
      anthropic.py
      ollama.py
      gemini.py
    media/
      image.py
      video.py
      audio.py
    tools/
      search.py
      browser.py
      github.py
      cloudflare.py
      telegram.py
  state/
    repository.py            # persistence interface
  storage/
    artifacts.py
  tests/
    unit/
    integration/
  docs/
\`\`\`

This is a target layout, not a claim that all modules or adapters already exist.

## 8. Delivery phases

### Phase 0 — Architecture and contracts
Approve this architecture, define canonical contracts, project boundaries, action classes, and provider catalog format.

### Phase 1 — Safe multi-provider foundation
Implement provider registry, capability catalog, normalized model adapter contract, health/availability checks, budget guard, queue, task state, and mock-based tests. Keep Telegram as an interchangeable command adapter.

### Phase 2 — First model routes
Add Zharf as one gateway adapter, direct compatible providers where authorized, and local Ollama as an optional route. Verify each model and route separately; do not assume a subscription grants API access.

### Phase 3 — Tools and project workspaces
Add read-only research, local workspace, GitHub read-only then approved writes, artifact storage, and project-specific permissions.

### Phase 4 — Media and specialist capabilities
Add image, video, audio, design, analytics, and marketing adapters based on actual credentials, terms, cost, and available APIs.

### Phase 5 — Mobile command center and operations
Add dashboard, monitoring, task history, budgets, provider health, alerts, and controlled automation.

### Phase 6 — Production hardening
Run unit/integration/security tests, backup/restore, audit review, rate limits, load tests, recovery drills, and deployment approval workflow.

## 9. Acceptance criteria before expanding integrations

- A provider can be added or disabled without editing orchestration logic.
- A capability can have multiple eligible providers and ordered fallbacks.
- A provider outage triggers bounded fallback and leaves an auditable record.
- Unknown cost or missing authorization pauses execution.
- Project A cannot read or write Project B's workspace without explicit policy.
- Every external or irreversible action is blocked until approved.
- Restarting the service restores pending tasks and approval state safely.
- Tests cover routing, fallback, budget blocks, access controls, approval ownership, duplicate tasks, path traversal, and recovery.
- Documentation distinguishes implemented, tested, and live-verified features.

## 10. Current implementation status

The existing bridge.py is an early single-flow prototype. It currently demonstrates a narrow GPT-supervisor/Claude-builder path and Telegram approval for local file writes. It is not the target architecture and must not be expanded into a Claude-only or Zharf-only product.

Next engineering work should implement Phase 0/1 contracts and modular foundation before adding more provider-specific workflows. Do not bolt on media, GitHub, Cloudflare, or more model integrations until shared contracts, routing, policy, and task state are in place.
