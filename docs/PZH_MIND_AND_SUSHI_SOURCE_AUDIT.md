# PZH Mind Website & Sushi Show — Source Audit
Date: 2026-12-22

## PZH Mind Website

- The private GitHub repository `pzhmindai/PZH-Mind-Website` exists and contains a Base44/Vite application source tree, including `src/`, `base44/`, and root build/configuration files.
- Its `package.json` identifies a Vite app using `@base44/sdk` and provides `npm run build`, `npm run lint`, and `npm run typecheck` scripts.
- The repository README explicitly says this is a source-control mirror of the Base44 application, not yet connected to production hosting. A push here does not automatically update Base44 or `pzhmind.ir`.
- Do not publish production changes or alter DNS/hosting based on this repository alone. The README requires a controlled release and explicit owner approval.
- The Library item `فایل pzhmind.zip` (964 bytes) was inspected: it contains seven empty CSV exports (ContactRequest, Project, ResumeEntry, Service, SiteSettings, Skill, StackItem). It is not a source-code backup and contains no exported records.
- Several PZH logo/emblem files are explicitly filed under `Logo Concepts - Not Approved`. No official logo was verified in this pass.

## Sushi Show

- The authoritative current project record is the Library file `SUSHI-SHOW-CURRENT-STATE.md`, supported by `SUSHI-SHOW-THINK-TANK-RESEARCH-2026-11-16.md` and `SUSHI-SHOW-SEASONAL-CONTENT-CALENDAR.md`.
- Confirmed creative rules: dog-only show; Sushi is the host; different dog guest per interview; a second format visits dog boarding/day-care and dog-related locations; YouTube primary, Instagram secondary; owner approval before publication.
- Approved set direction: Tehran rooftop/roof garden at sunset, skyline, lights, plants, two dog seats, table and microphones. Preserve the selected set; do not restart concept selection.
- Technical checkpoint records local n8n 2.47.7 and Ollama 0.40.16 with qwen3:8b. The intended flow is Manual Trigger → Ollama Message a Model → Edit Fields. The three-node connection and full-workflow execution were not verified in the checkpoint; do not claim automation is complete or 24/7.
- Existing images/storyboards/videos are references, not automatically approved canon. Review before reuse.

## GitHub and cleanup status

- Existing GitHub repositories available under `pzhmindai`: `PZH`, `PZH_MASTER_HUB`, `PZH-Mind-Website`.
- This audit is documentation only; it does not upload Library images, video assets, or the Burgerism source ZIP.
- No local Android phone files were scanned or deleted. Library organization is not equivalent to freeing phone storage.
- Preserve all source candidates and media until a verified remote backup exists and file identity/duplicates are checked.

## Next safe actions

1. Inspect the full PZH website repository and verify build/test status in CI or a controlled environment.
2. Identify the official PZH logo from the actual application assets and live site; keep unapproved concepts archived.
3. Review Sushi Show visual assets for duplicates and mark approved canon versus exploratory concepts.
4. Create dedicated private source repositories and upload binary source/assets using a verified binary-capable path before considering any cleanup.
