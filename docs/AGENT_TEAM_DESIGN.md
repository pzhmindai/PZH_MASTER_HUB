# PZH Agent Team — Research and Execution Design

Last reviewed: 2026-12-20

## Objective
Build a persistent, model-independent team that researches opportunities and advances PZH projects every day. Separate weekly market/tool research from daily project execution.

## Verified baseline
- GitHub repository: pzhmindai/PZH_MASTER_HUB (private).
- Existing project registry and execution plan are present.
- The current registry marks local Windows access, n8n runtime, Base44/Manus synchronization and automated sync as unverified/not configured.
- Connected social analytics accounts were previously verified through Windsor.ai: Instagram pouya_pzh, Instagram sushi_show_live, and YouTube pouyapazhand1984@gmail.com. Recheck before any operation.
- No local agent runtime, persistent cloud runner, or end-to-end agent execution has been verified in this workspace.

## Candidate infrastructure — research shortlist, not installed
1. OpenHands Agent Canvas — preferred first hands-on evaluation for a local-first, model/harness-neutral coding-agent control surface. Supports multiple agents in isolated Git worktrees, scheduled/event automations, GitHub integration, and local/VM/cloud backends. It can connect ACP-compatible agents such as Codex, Claude Code and Gemini CLI. Local execution requires the host machine to be running; cloud/VM requires a separately configured backend.
2. Fusion — promising software-factory option for planning, implementation, review and delivery across isolated Git worktrees, with multiple models/nodes and optional Paperclip integration. Treat as a candidate; validate project maturity, setup, Windows compatibility, licensing, model access and cost before adoption.
3. Paperclip — candidate business/agent-company control plane for goals, budgets, roles, tasks, permissions and agent coordination. Pair with a delivery runtime only if it adds value.
4. Tencent LoopForge — promising self-hosted coding workflow engine with reusable agent/script/human-approval stages and sandboxed PR delivery. Evaluate separately; avoid adding it if OpenHands/Fusion already covers the needed workflow.
5. n8n — candidate for non-coding business workflows (forms, notifications, content operations and integrations), but do not assume installed/hosted until local and remote runtime checks pass.
6. Base44 — retain for existing app UI/data prototypes; do not make it the sole agent execution engine. Diagnose GitHub connection/export on a real app before replacing it.

## Agent roles
- Portfolio Orchestrator: reads the project registry, chooses one highest-value eligible task, checks dependencies and assigns work.
- Research Scout: scans official product pages, release notes, GitHub, Hugging Face, YouTube creator channels, forums and independent demonstrations; stores source links, dates and evidence.
- Project Analyst: reviews project-specific state and defines acceptance criteria.
- Builder: creates code, documents, scripts, designs or content drafts in an isolated project workspace.
- QA Reviewer: independently checks factual accuracy, brand constraints, security, tests and acceptance criteria.
- Operations Agent: handles approved low-risk routine checks, task queues, analytics reads and report preparation.
- Reporter: records status, artifacts, links, test results, blockers, cost and next action.

## Project workstreams
- PZH Mind / Project Machine: website and service delivery, project intake, proposal drafts and internal workflow; never send customer messages or make commitments without approval.
- Sushi Show: research, hooks/scripts, production briefs, captions, thumbnails and analytics; never publish, delete or repost without explicit approval.
- Insurance AI: demo/forms and synthetic test leads only; do not put real customer or insurance data in GitHub or public test environments; no outbound contact without approval.
- Burgerism: inspect existing prototype and document issues; no admin changes or deletion without inspection and approval.
- Meridian: recover scope and files before implementation.
- Parallel Path: continue framework documentation and prototype planning.
- Wallex/trading automation is out of scope for this build.

## Daily execution loop
1. Read project registry and current task queue.
2. Select at most one top-priority task per active workstream, based on verified state and dependencies.
3. Research only what is needed; cite official sources and dated evidence.
4. Produce a concrete artifact in a project-specific branch/workspace.
5. Run available checks/tests; if execution is unavailable, label it NOT TESTED.
6. Independent QA reviews the artifact.
7. Save logs, output links, changed files, test evidence, blockers and next action.
8. Stop at human approval gates for publishing, external messages, payments, account changes, production deployment, data migration, destructive actions or legal/financial commitments.

## Weekly research loop
- Scan global AI products and companies, not just one model provider.
- Review official changelogs/docs, GitHub projects, Hugging Face, Product Hunt, developer communities and relevant YouTube channels.
- Compare real deliverables, model/provider flexibility, GitHub/file access, scheduling, persistence, Windows support, local/self-hosted options, region/payment restrictions, licensing, privacy, pricing and usage limits.
- Recommend at most three practical experiments; keep a rejected/monitor list to avoid repeated rediscovery.

## Required controls
- Separate projects and their credentials, files and task histories.
- Never store API keys, passwords, private customer data or insurance records in Git.
- Use isolated branches/worktrees; never auto-merge to main.
- No automatic public publishing, customer outreach, purchases, account creation, paid API activation, production deployment, or destructive changes.
- Every claimed completion must link to an artifact and evidence. Distinguish PLANNED, BUILT, TESTED and DELIVERED.
- If no persistent runner is available, agents may research and draft only; do not claim unattended execution.

## First implementation sequence
1. On the user's Windows laptop, inventory existing Docker, n8n, OpenHands, Fusion, Git and local model services without installing or deleting anything.
2. Evaluate OpenHands Agent Canvas against Fusion and LoopForge using one harmless task in a disposable copy/branch of PZH_MASTER_HUB.
3. Verify model access options, including local Ollama where suitable, and document quality/cost trade-offs.
4. Select one runtime only; do not install multiple competing orchestrators.
5. Build and test a daily task-intake → plan → build → QA → artifact/log → report workflow.
6. Add project-specific agents only after the shared workflow passes an end-to-end test.
