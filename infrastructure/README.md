# Infrastructure Registry

**Last reviewed:** 2026-12-20  
**Status:** Documentation initialized; live integrations not verified.

## Purpose
Track the infrastructure used by PZH Mind and its projects without treating planned or previously reported components as currently connected.

## Known or previously reported components

| Component | Reported role | Current verification |
|---|---|---|
| GitHub | Central private repository and version history | Connected; this repository is being updated |
| Base44 | No-code app/site prototypes | Project URLs recorded; live integrations not verified |
| Manus | Site and media prototyping | Previously used; current access/state not verified |
| Cloudflare | DNS and web infrastructure | Account/domain configuration not verified |
| Docker Desktop | Local containers | Previously reported installed; current machine state not verified |
| Ollama | Local model runtime | Previously reported at 127.0.0.1:11434; not reachable from this workspace |
| OmniRoute | Local model/API routing | Previously reported at 127.0.0.1:20128; not reachable from this workspace |
| n8n / APIs | Workflow automation | Planned/possible; no active workflow verified |

## Integration status

- GitHub repository access: **connected**.
- Automatic synchronization from the user's Windows disk: **not configured**.
- Base44 ↔ GitHub synchronization: **not verified**.
- Manus ↔ GitHub synchronization: **not verified**.
- Production deployment pipeline: **not configured or verified**.
- Secrets management: **not configured here**.

## Operating rules
1. Never commit API keys, passwords, tokens, private keys, customer records, or insurance/financial personal data.
2. Keep secrets in a dedicated secret manager or local environment variables; commit only sanitized `.env.example` files.
3. Record each integration's owner, purpose, scope, status, last test, and failure mode before calling it operational.
4. Test integrations in a non-production environment first.
5. Do not enable deployment, billing, trading, or customer messaging automation without explicit approval.

## Next infrastructure milestones
- [ ] Inventory the Windows project folders and local tool versions.
- [ ] Identify the canonical source repository for each codebase.
- [ ] Configure a tested local Git workflow and remote push.
- [ ] Add CI checks for documentation and safe configuration files.
- [ ] Configure deployment only after target environments and rollback steps are documented.
- [ ] Test any scheduled or event-driven sync end-to-end before describing it as automatic.
