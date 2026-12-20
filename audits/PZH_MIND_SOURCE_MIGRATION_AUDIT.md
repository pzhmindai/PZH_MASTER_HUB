# PZH Mind Source Migration Audit

Date: 2026-12-20
Status: source inspected; migration target blocked by available integration capabilities

## Verified source
- Base44 app: PZH Mind
- App ID: 6ac7867843f4886b14440692
- Source branch inspected: main
- Framework: Vite + React
- Source tree: 118 files under src/
- Existing Base44 sandbox Git remote points to Base44-managed Cloudflare artifact storage, not GitHub.
- `npm run build` completed successfully during this audit. The only reported warning was stale Browserslist/caniuse-lite data.

## Migration exclusions and review requirements
The app root contains non-source material under `brand_tmp/`, including CSV exports, a resume PDF, image assets and archive files. These must not be copied wholesale into a public repository. The large root-level `folder.html` is an archival/export artifact and is not assumed to be part of the deployable application. No `brand_tmp` references were found in `src/` during the initial path scan.

A heuristic scan found email-like and phone-like literals in several source files. This is not proof of a credential leak, but those literals must be reviewed before any public release. No values were copied into this report.

## Integration findings
- Base44 GitHub connect endpoint was discovered, but the live API returned HTTP 402: GitHub Integration is not available on the current Base44 plan (Builder plan or above required).
- Base44 source export endpoint is available, but its response is a binary ZIP and the Base44 execute API cannot return binary responses.
- GitHub connector identity is `pzhmindai` and has admin/push permission on the existing repositories.
- Existing repositories visible to the connector: `pzhmindai/PZH` (public, empty) and `pzhmindai/PZH_MASTER_HUB` (private).
- GitHub connector tools available in this environment do not expose repository creation or repository visibility changes.
- The empty public `PZH` repository is deliberately not being used for this source migration because the source contains identity/contact literals and the app root includes private exports and personal documents.

## Safety and release status
- No production site was changed.
- No Base44 app files were changed.
- No GitHub repository was created, renamed, or made public.
- No deployment or production sync was run.
- Current production hosting/domain mapping for pzhmind.ir remains unverified.

## Next viable path
Use a private GitHub repository created under `pzhmindai`, then import a reviewed source export that excludes `brand_tmp/`, `folder.html`, build output, dependencies, and any personal/credential material. If Base44's GitHub plan restriction remains, perform the initial source import through a secure local Git workflow, then validate the build and deploy only after a separate approval.
