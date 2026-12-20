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
- Base44 GitHub connect endpoint was discovered and its exact contract inspected. It creates a new private repository and pushes the app's code with full history, but only when the workspace plan includes GitHub integration.
- Live calls to Base44 GitHub connection and organization endpoints returned HTTP 402: GitHub Integration is not available on the current Base44 plan (Builder plan or above required). Therefore the native connect flow cannot currently create the target repo.
- Base44 source export endpoint is available, but its response is a binary ZIP and the Base44 execute API cannot return binary responses.
- Base44 CLI is present in the app sandbox and exposes an `eject` command for exporting source. However, the actual `base44 eject` attempt failed with `Not logged in`; the sandbox identity option did not provide CLI authentication for this command. No credentials were printed, requested, or changed.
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
Create an empty private GitHub repository named `PZH-Mind-Website` under `pzhmindai` (do not add a README, license or .gitignore). Once it exists and is visible to the connected GitHub connector, the source can be imported through a controlled local/connector workflow, excluding `brand_tmp/`, `folder.html`, build output, dependencies, and any personal/credential material. Then validate the build and deploy only after a separate approval.

Alternative: upgrade Base44 to a plan that includes GitHub integration, then use its native connect flow to create the private repository and push the full app history. No upgrade or purchase has been initiated.


## Update — 2026-12-20: private GitHub source mirror created

- Repository: https://github.com/pzhmindai/PZH-Mind-Website
- Visibility: private (verified through repository metadata).
- Source baseline: 142 UTF-8 files imported from Base44 into `main`.
- Included: root app/build configuration, `src/`, and `base44/` entities/functions.
- Excluded: `brand_tmp/`, personal resume material, CSV exports, archives, and `folder.html` files.
- README was corrected to state that this repository is not yet connected to Base44 or `pzhmind.ir`; Base44 GitHub integration is unavailable on the current plan.
- Build verification: `npm run build` passed in the Base44 app sandbox (exit code 0; only stale Browserslist data warning).
- A GitHub Actions build workflow was added to verify future pushes and pull requests. No completed GitHub Actions run was visible at the time of this update.
- Production deployment, domain changes, Base44 app edits, and PR merges were not performed.
- Next: verify GitHub Actions build, establish preview/staging, then decide on an approved deployment/sync route.


## Follow-up verification — GitHub Actions and dependency inventory (2026-12-20)

- GitHub Actions run `50608469874` on `main` completed with conclusion `success`; checkout, Node setup, dependency installation, and Vite build all succeeded.
- A repeat `npm run build` in the Base44 app sandbox also exited 0.
- Added `docs/ASSET_AND_RUNTIME_DEPENDENCIES.md` to the PZH Mind repository. It records the current Base44/Wix image hosts and confirms that backend/auth/data remain Base44-dependent.
- The image files themselves have not been copied into GitHub; references remain unchanged to avoid breaking the current site.
- No production code, DNS, hosting, Base44 app, or deployment settings were changed.
