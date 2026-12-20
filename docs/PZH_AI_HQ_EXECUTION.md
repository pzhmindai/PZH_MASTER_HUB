# PZH AI HQ — Execution Plan

Last verified: 2026-12-20

## Verified connected infrastructure
- GitHub account has admin/push access to `pzhmindai/PZH_MASTER_HUB`, `pzhmindai/PZH-Mind-Website`, and `pzhmindai/PZH`.
- `PZH_MASTER_HUB` is the private portfolio/documentation hub and already contains project registry, architecture, sync policy, inventory checklist and project briefs.
- Windsor.ai currently reports connected Instagram accounts: `pouya_pzh` and `sushi_show_live`.
- Windsor.ai currently reports a connected YouTube account: `pouyapazhand1984@gmail.com`.
- Windsor.ai lists an n8n connector, but no n8n account is currently connected there. A manual connection form is available and asks for host and (optional) API key.
- The Windsor.ai n8n connector is a data connector; its presence does NOT prove that a persistent n8n automation server is installed or running.
- No local Windows filesystem or local n8n runtime has been verified from this session.

## Decision: one execution backbone
Use one persistent n8n runtime as the initial workflow engine, if the existing installation can be found and verified. Do not introduce LangGraph, CrewAI or a second orchestration framework in the first release. Agent roles are configurations/workflow steps, not separate subscriptions by default.

## First working team
1. Operations Manager — breaks a project objective into trackable tasks.
2. Research Agent — gathers source-backed inputs.
3. Producer Agent — creates the requested artifact.
4. Quality Agent — checks constraints, factual support and project-specific brand rules.
5. Analyst Agent — reads outcome metrics and compares with baseline.
6. Optimizer Agent — proposes a revision based on measured evidence.
7. Reporter Agent — summarizes completed, failed, blocked and approval-pending work.

## First end-to-end pilot: Sushi Show
Idea intake → research → script/production brief → brand and quality review → human approval → publishing step → metrics collection → performance analysis → revision brief.

Publishing and external messaging stay approval-gated. A low like count alone must never trigger deletion or reposting.

## Rollout order
1. Verify existing n8n runtime on the user's Windows machine or existing hosted environment. Do not reinstall before inventory.
2. If a runtime exists, verify health, version, credential handling, backups and execution logs.
3. Connect the runtime to a durable task store and GitHub project configuration.
4. Build and test a harmless task-intake workflow.
5. Build the Sushi Show pilot and verify a full run with logs and persisted artifacts.
6. Add Insurance AI lead workflow in a test environment; protect customer data and require approval for outbound contact.
7. Add PZH Mind, Burgerism, Meridian and Parallel Path as isolated project workspaces.
8. Add Wallex analysis/backtesting only; no live orders or transfers without separate explicit approval.

## Immediate user action when requested
To connect Windsor.ai's n8n data connector, use the generated onboarding link from the assistant and enter the n8n host/API key in the secure provider form. Do not paste secrets into chat. This connector is optional for the first local runtime health check and is not the same as installing n8n.

## Definition of done
A component is only marked BUILT after it exists in the runtime. It is only marked TESTED after a real end-to-end test. A prompt, architecture document or GitHub commit alone is not a running agent system.
