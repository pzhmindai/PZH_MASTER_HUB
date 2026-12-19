# AI Agent Registry

**Last reviewed:** 2026-12-20  
**Status:** Registry initialized; no production agent deployment verified.

This directory is the index for agents and automation workflows. A project concept or documented plan is not evidence that an agent is deployed or connected to live accounts.

## Agent inventory

| Agent / capability | Project | Intended responsibility | Status |
|---|---|---|---|
| PZH Mind assistant | PZH Mind | Website assistance and lead routing | Planned / implementation not verified |
| Insurance lead assistant | PZH Insurance AI | Lead intake, qualification, follow-up support | Prototype reported; live integrations not verified |
| Sushi Show content workflow | Sushi Show | Research, scripting, production support | Workflow concept; automated production not verified |
| Wallex analysis agent | Wallex Trading Analysis | Market data analysis, backtesting, risk checks | Research/planning; no live trading agent verified |
| Parallel Path companion | Parallel Path | Structured reflection, goals, progress support | Framework defined; product not verified |

## Required record for each agent
Create one folder per agent and include:
- `README.md`: purpose, owner, scope, status, dependencies.
- `SPEC.md`: inputs, outputs, tools, permissions, boundaries.
- `EVALUATION.md`: test cases, expected behavior, results, known failure modes.
- `CHANGELOG.md`: dated changes.

## Safety and release gates
- Least-privilege access; no shared credentials in source control.
- Human approval for external messages, publishing, spending, account changes, or irreversible actions.
- Financial/trading agents must default to read-only or paper-trading mode; no live order placement without explicit authorization.
- Health, insurance, and customer data must be minimized and protected.
- Never claim production readiness without repeatable tests and documented monitoring/rollback.
