# Burgerism Source Audit — 2026-12-22

## Primary source candidate

Library file: `/PZH Mind/05 - Burgerism/00 - Source Candidates/BURGERISM_PRIMARY_SOURCE_CANDIDATE_2026-09-30.zip`

- Archive contains 242 files (the ZIP central directory lists 242 file entries), approximately 10.6 MB compressed.
- Includes React/Vite client, Node/TypeScript server, Drizzle schema/migrations, tests, local assets, package manifest and handoff reports.
- Package name/version: `burgerism@1.0.0`; package manager: pnpm 10.4.1.
- Build script: `pnpm build`; tests: `vitest run`; type check: `tsc --noEmit`.
- `.gitignore` excludes environment files, build output, dependencies, databases and runtime artifacts.
- `.env.example` contains placeholders only; no actual `.env` file was present in the archive.

## Admin credential audit

- No fixed admin username/password pair or obvious plaintext admin password was found in the primary source candidate.
- Admin API routes use an `adminProcedure` gate requiring an authenticated user whose role is `admin`.
- The source expects runtime identity/auth configuration, including `OAUTH_SERVER_URL`, `OWNER_OPEN_ID`, `JWT_SECRET`, and database configuration. These are environment settings, not credentials supplied in the archive.
- Do not publish production environment values, OAuth tokens, database URLs, API keys or session secrets to GitHub.
- The older Python/Flask archive uses environment-based admin identity configuration and does not provide a verified, usable username/password pair either. It is an older separate implementation and is archived, not the primary source.

## Asset and catalog status

- The primary archive includes local WebP menu/brand assets and a dedicated asset cleanup report.
- Reports conflict on catalog count: the finalization report describes 39 products and 39 images, while the production verification report records 38 catalog products plus one extra WebP asset. This must be reconciled against the actual seed/catalog before deleting any image.
- A duplicate image mapping was identified in an earlier audit: garlic bread and garlic-bread-white-pizza resolve to identical image bytes. Do not remove until catalog references are reconciled.
- Payment provider and SMS/OTP delivery are reported as not configured; production deployment is not independently verified.

## Other archive classification

- `Burgerism_Tehran_Complete_Site (2).zip`: older standalone Python/Flask implementation; moved to the Library archive.
- `Burgerism_Claude_Final_Handoff.zip`: mostly supporting assets, prompt and captured web reference; moved to the Library archive.
- Prior HTML previews and alternate source exports remain preserved in the Library archive.

## GitHub handling

This audit note is stored in the private `pzhmindai/PZH_MASTER_HUB` repository. The binary source archive has **not** been uploaded to GitHub yet. The available GitHub connection currently exposes the existing repositories but no repository-creation or binary-file upload workflow was available in this pass. Do not mistake this audit note for a full source mirror.

## Next safe steps

1. Reconcile 38-vs-39 catalog count and exact menu-image references.
2. Run a clean build and tests from the primary source candidate in a controlled environment.
3. Create/use a dedicated private Burgerism repository and upload the sanitized source tree (not secrets, local databases, credentials or generated build folders).
4. Verify the repository contents before deleting or removing redundant phone/library copies.
