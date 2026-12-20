# PZH Project Separation & Release Blueprint

**Status:** Approved implementation blueprint; deployment integrations are not yet configured.
**Owner:** PZH Mind
**Canonical hub:** `pzhmindai/PZH_MASTER_HUB`

## 1. Repository roles

The master hub is the portfolio control plane. It stores:
- project registry and status;
- architecture and integration records;
- decisions, release records and links to project repositories;
- shared policies and reusable non-secret templates.

It must not become a dumping ground for every application's source code, customer data, generated media or credentials.

## 2. Proposed project repositories

Create these as **private repositories** unless a project is explicitly approved for public release.

| Repository | Purpose | Initial state |
|---|---|---|
| `PZH-Mind-Website` | PZH Mind website source and deployment config | Create after source platform/export is identified |
| `Burgerism` | Burgerism website/app source | Create after Manus source/export is recovered |
| `Meridian` | Meridian source and site | Create after project source is located |
| `PZH-Insurance-AI` | Insurance lead app source; synthetic test data only | Create after Base44 export/source path is verified |
| `Sushi-Show` | Show production tooling, scripts and metadata | Separate from large media assets |
| `Parallel-Path` | Product source and documentation | Create when implementation source exists |
| `Wallex-Analysis` | Read-only research, data pipeline and backtesting source | No live trading credentials or order automation |

Do not create empty repositories merely to make the portfolio look complete. First verify source ownership, exportability, and deployment target. The hub remains the index for projects that do not yet have source code.

## 3. Standard structure inside each code repository

```text
README.md
CHANGELOG.md
.env.example
.gitignore
docs/
src/                 # or app/ for framework-specific apps
tests/
.github/
  workflows/
    ci.yml
```

Adapt this structure to the actual framework; do not force a framework or move files before inventory.

## 4. Change and release lifecycle

1. Work on a feature branch, never directly on production's deployment branch.
2. Run formatting, lint, type checks and tests appropriate to the actual stack.
3. Build a preview/staging deployment from the branch or pull request.
4. Verify routes, forms, authentication, mobile layout and key user journeys.
5. Open a pull request with a summary, screenshots/preview URL, test results and rollback note.
6. Merge only after review and explicit production-release approval.
7. Deploy the approved commit to the production site.
8. Record commit SHA, deployment URL, timestamp, result and rollback reference in the hub.

## 5. Source-of-truth and sync rules

- Each project has exactly one declared canonical source repository.
- GitHub is the source of truth for code only after the actual source has been safely imported and verified.
- Base44, Manus, Cloudflare and other hosts are separate systems; GitHub connection does not automatically synchronize them.
- Prefer one-way export/import until a supported bidirectional sync is proven.
- Never configure two independent systems to overwrite the same files.
- Keep generated video, large binaries and private datasets in suitable storage; link/version them from the repository.
- Never commit secrets, customer records, insurance applications, health details, or exchange credentials.

## 6. Required integration record

For each project, record:
- source platform and canonical project/workspace;
- repository and default branch;
- hosting/deployment provider and production URL;
- preview URL and build trigger;
- environment variables by **name only**, never values;
- sync direction and conflict behavior;
- CI/build/test status;
- rollback method and last successful deployment.

## 7. Rollout order

1. PZH Mind website: identify actual source, export safely, create repo, build preview, test deploy and rollback.
2. Burgerism: recover source and admin/test flow; keep isolated.
3. Meridian: locate source and verify ownership/stack.
4. PZH Insurance AI: export source if supported; use synthetic data for tests.
5. Sushi Show and Parallel Path: separate code/tooling from media and user data.
6. Wallex Analysis: research-only repository, with no live trading integration.

## 8. Current verified limitations

As of this blueprint:
- The private master hub is accessible through the connected GitHub integration.
- The hub contains project documentation and registry files.
- Project application source code has not yet been verified inside this hub.
- Windows local folders are not connected to this chat workspace.
- Base44/Manus synchronization and production deployment pipelines are not configured or tested.
- No production website should be assumed to deploy from this repository.

## 9. Definition of done for each website

A website is considered connected only when all are true:
- its real source is present in the correct private repository;
- a harmless change on a feature branch produces a successful preview;
- tests and critical user journeys pass;
- approved merge deploys the exact commit to the intended production site;
- deployed commit can be identified;
- rollback to the previous known-good release has been tested.
