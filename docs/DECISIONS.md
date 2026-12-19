# Decision Log

This log records confirmed decisions and distinguishes them from proposals or items awaiting validation.

## 2026-12-20 — GitHub hub established
- **Decision:** Use the private repository `pzhmindai/PZH_MASTER_HUB` as the central documentation and project-index hub.
- **Reason:** Keep project records organized in one private, version-controlled location.
- **Scope:** Documentation and approved project files; not a claim that every local project file has been migrated.
- **Status:** Implemented for the current documentation set.

## 2026-12-20 — Public repository excluded from sensitive hub data
- **Decision:** Do not use the public `pzhmindai/PZH` repository for private project records or secrets.
- **Status:** Recorded.

## 2026-12-20 — Automatic sync is not yet enabled
- **Decision:** Do not describe synchronization from the Windows disk or external builders as automatic until a workflow is configured and tested.
- **Status:** Pending implementation and end-to-end verification.

## 2026-12-20 — Preserve originals and require approval for consequential changes
- **Decision:** Do not delete or overwrite original project assets, credentials, customer data, or production resources without review and explicit approval.
- **Status:** Operating rule.

## Open decisions
- Canonical code repository for each project.
- Windows local workspace path and inventory.
- Which external platforms should sync with GitHub, and in which direction.
- Deployment targets, branch protections, CI policy, and rollback procedure.
