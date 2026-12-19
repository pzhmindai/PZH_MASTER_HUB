# Access Register

**Last reviewed:** 2026-12-20  
**Purpose:** Record where access exists and who must verify it, without storing credentials.

> Never add passwords, API keys, access tokens, recovery codes, private keys, session cookies, or personal identity documents to this file or Git history.

## Access status

| Service / resource | Known account or resource | Connection status in this workspace | Permission / scope | Next verification |
|---|---|---|---|---|
| GitHub | `pzhmindai/PZH_MASTER_HUB` | Connected | Repository read/write access used for documentation commits | Confirm branch protections and collaborator list |
| GitHub | `pzhmindai/PZH` (public) | Previously observed | Public repository; do not store confidential data | Decide whether it has a future public-facing purpose |
| PZH Mind | `pzhmind.ir` | Website URL known; admin access not verified | Unknown | Verify registrar, DNS, hosting, CMS/builder and admin owner |
| Base44 | PZH Mind and Insurance AI app URLs recorded in project files | External connection not verified | Unknown | Verify app ownership, collaborators, GitHub sync/export capability |
| Manus | Burgerism demo and prior media/site work | External connection not verified | Unknown | Verify workspace ownership and export/source access |
| Cloudflare | Domain/DNS infrastructure | Account connection not verified | Unknown | Verify domain zone, DNS, registrar relationship and access roles |
| Wallex | Trading analysis target | No exchange account/API connection verified | No trading permission granted | If needed, create read-only API only after explicit approval |
| Azki Seller | Insurance workflow target | No connection verified | No access or automation verified | Verify permitted integration path and partner requirements |
| Local Windows machine | Project workspace | Not connected to this workspace | No local disk access | Inventory folders and establish a tested Git remote workflow |

## How to update this register
For each service, record:
- Account owner (role or team; avoid personal sensitive details).
- Resource name / non-secret identifier.
- Access method (OAuth, GitHub App, API integration, local CLI).
- Minimum required permissions.
- Status: `not_checked`, `available`, `connected`, `tested`, `blocked`, or `revoked`.
- Last verification date and next action.

## Approval requirements
Explicit approval is required before granting new users access, expanding permissions, connecting production systems, enabling billing, publishing, sending customer messages, or enabling live trading.
