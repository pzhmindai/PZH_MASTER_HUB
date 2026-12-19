# PZH Mind — Architecture Overview

## Intended layers
1. **Portfolio and project records** — this repository stores project documentation, decisions and links.
2. **Project source code** — isolated repositories or clearly separated project directories.
3. **Application platforms** — Base44, Manus and hosting services; each needs its own export/API/webhook integration.
4. **Automation** — GitHub Actions or an external orchestrator may validate, package or synchronize approved assets once configured.
5. **Data and media** — store customer/private data and large media in suitable access-controlled systems, not in Git source history.

## Current verified state
- Private GitHub repository is connected and contains project documentation.
- No local Windows filesystem connection is verified.
- No Base44/Manus synchronization is configured.
- No automated sync workflow has been installed or tested.

## Next architecture milestone
Inventory local folders and service exports, map each project to its source of truth, then configure and test one low-risk synchronization path before scaling it.
