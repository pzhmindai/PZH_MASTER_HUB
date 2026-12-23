# PZH Bridge status

## Architecture
- [x] Provider-neutral target architecture documented.
- [x] Capability-first routing, provider adapters, project isolation, budgets, approvals, fallback, and phased delivery defined.
- [ ] Phase 0/1 shared contracts and modular orchestration foundation implemented.

- [x] Prototype routes one configured GPT model and one configured Claude model through Zharf-compatible endpoints (not yet live-verified; prototype only).
- [x] Telegram polling with numeric user allowlist.
- [x] Telegram control restricted to allowlisted users in private chats.
- [x] Owner-chat check for approve/reject commands.
- [x] Existing workspace files are not overwritten by approved proposals.
- [x] Duplicate paths and replacement of an already-pending proposal are blocked.
- [x] Windows setup and launch helper scripts added.
- [x] Proposed local file writes require explicit Telegram approval.
- [x] After an approved write, GPT reviews the actual saved file contents.
- [x] Workspace path validation; .env and key files blocked.
- [x] Shell execution, Git push and deployments deliberately disabled.
- [ ] Automated tests have been authored but have not yet been executed.
- [ ] Install on the user's Windows laptop.
- [ ] Add Zharf API key and Telegram bot token securely on that laptop.
- [ ] Verify selected models and account access; no live API request has been made.
- [ ] Run the first intentionally authorized live request.
- [ ] Add GitHub read/write integration with review and approval.
- [ ] Add Cloudflare deployment integration with explicit approval.

Branch: feat/pzh-bridge-zharf
Repository: pzhmindai/PZH_MASTER_HUB
No credentials are included. No live API requests have been made.
