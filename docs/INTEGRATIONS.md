# Integration Register

**Last reviewed:** 2026-12-20  
**Status:** Inventory baseline; integrations below are not assumed to be live.

## Integration matrix

| Source | Destination | Intended purpose | Current status | Acceptance test |
|---|---|---|---|---|
| Windows local workspace | GitHub private hub | Version control and backup of approved project files | Not configured | Commit a harmless test file locally, push, fetch it, then verify history |
| GitHub | PZH Mind website/build system | Track approved site source and releases | Not verified | Confirm repository link, build trigger, successful staging deployment and rollback |
| Base44 | GitHub | Export/version app source and documentation | Not verified | Make a harmless test change and verify exactly what syncs and in which direction |
| Manus | GitHub | Preserve exportable source/assets where supported | Not verified | Export a test project and compare files |
| GitHub | CI checks | Validate Markdown and JSON on changes | Not configured | Run checks on a test branch; confirm failure on invalid fixture |
| GitHub | Deployment target | Controlled release of approved production changes | Not configured | Staging deployment, smoke test, rollback test, then explicit production approval |
| Insurance intake | CRM / Azki Seller | Transfer qualified leads and support follow-up | Not verified | Use synthetic lead data; verify consent, field mapping, duplicate handling and audit trail |
| Wallex market data | Analysis environment | Read-only market data for research/backtesting | Not connected | Validate timestamps, missing data, fees and reproducible historical results |

## Sync design principles
1. Define one canonical source of truth per project before enabling sync.
2. Prefer one-way sync until conflicts and ownership are understood.
3. Never sync secrets or restricted customer data into Git.
4. Use staging and synthetic data for integration tests.
5. Log sync time, source revision, destination revision, result and errors.
6. Do not silently overwrite conflicting files; stop and request reconciliation.
7. Do not enable production deploys, external messaging, paid services or trading actions without explicit approval.

## Current conclusion
GitHub is currently the central documentation hub. This does **not** mean the Windows disk, Base44, Manus, Cloudflare, insurance systems, or exchange accounts are automatically synchronized. Each integration remains unverified until its acceptance test passes.
