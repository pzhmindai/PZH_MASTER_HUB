# Synchronization and File Management Policy

## Current state
- GitHub connection: available.
- Private central repository: `pzhmindai/PZH_MASTER_HUB`.
- Local Windows disk access: not connected/verified in this workspace.
- Automatic synchronization: NOT configured yet.

## Intended architecture
1. GitHub private repository is the canonical home for source code, project documentation and change history.
2. Each local project folder is connected to its matching repository path or dedicated repository.
3. Changes are committed and pushed through Git; use pull before editing and verify after push.
4. External services (Base44, Manus, hosting, social platforms and APIs) require their own supported integration, export or webhook. GitHub connection alone does not sync them automatically.
5. Keep large media, generated video, datasets and binary assets in suitable storage; document their location and version in GitHub rather than committing everything blindly.

## Safe onboarding sequence
1. Inventory local folders and connected applications.
2. Identify duplicates, secrets, generated files, large files and source-of-truth versions.
3. Create a backup before moving or renaming anything.
4. Add a project-specific `.gitignore` and secret-handling rules.
5. Connect Git repositories and configure tested sync/automation.
6. Verify with a harmless test file and read-back.

## Safety
- No deletion, bulk move, overwrite, credential rotation or public publication without explicit approval.
- Never commit `.env`, private keys, access tokens, passwords, customer records or insurance/financial personal data.
- Keep the master hub private.
