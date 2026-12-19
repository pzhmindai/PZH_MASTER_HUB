# Data Governance

**Last reviewed:** 2026-12-20  
**Status:** Policy baseline; no centralized production data store verified.

## Data classes

| Class | Examples | Repository handling |
|---|---|---|
| Public | Published website copy, public project descriptions | May be committed after review |
| Internal | Plans, architecture, non-sensitive project notes | Private repository only |
| Confidential | Contracts, pricing negotiations, private business records | Do not commit by default; store in approved restricted storage |
| Restricted / sensitive | Passwords, API tokens, personal customer data, insurance/health details, financial account data | Never commit to Git |

## Minimum handling rules
1. Collect only data required for a defined purpose.
2. Remove personal identifiers from examples, logs, screenshots, and test fixtures.
3. Use synthetic data for development and demonstrations.
4. Do not store credentials in Markdown, JSON, source files, issues, or commit history.
5. Restrict access to the minimum necessary people and services.
6. Define retention and deletion requirements before collecting customer data.
7. Report accidental exposure promptly and rotate affected credentials; deleting a file in a later commit does not erase its history.

## Allowed repository contents
- Sanitized schemas and sample payloads.
- Synthetic test fixtures.
- Data dictionaries and retention policies.
- Non-secret configuration templates.

## Not allowed
- Real customer exports or lead lists.
- Insurance applications, health information, identity documents.
- Exchange API keys, wallet credentials, recovery phrases.
- Passwords, access tokens, private certificates, database dumps.

## Project-specific notes
Insurance and finance-related projects require stricter access controls and data minimization. This repository is a project documentation/code hub, not an approved customer-data warehouse.
