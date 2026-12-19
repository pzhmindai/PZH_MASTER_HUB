# Local Windows Inventory — Safe Checklist

## Goal
Map existing work before moving or deleting anything. This document is a checklist, not proof that the disk has been scanned.

## What to collect
- [ ] Main work folders (including any previous `D:\Project Alpha` location).
- [ ] Project source folders and Git repositories.
- [ ] Documents, PDFs, spreadsheets and project briefs.
- [ ] Images, video, audio, brand assets and reference media.
- [ ] Exports/backups from Base44, Manus and other services.
- [ ] Tool configuration locations (record paths only; do not copy secrets).
- [ ] Existing Git remotes, branch names and latest commit IDs.

## For each folder, record
| Field | Value |
|---|---|
| Folder path | |
| Project | |
| Approximate size | |
| Last modified | |
| Git repository? | |
| Duplicate/backup? | |
| Contains secrets or personal data? | |
| Proposed destination | |
| Verified by/date | |

## Safety rules
1. Do not upload `.env`, tokens, API keys, passwords, private keys, customer data or insurance records.
2. Do not delete, rename or move originals during discovery.
3. Identify the authoritative copy before merging duplicates.
4. Back up first; verify file counts and hashes after any approved copy.
5. Upload only source code and documentation suitable for a private Git repository; use external storage for large media.
6. If sharing an archive for review, create a sanitized copy and exclude credentials and private data.
