---
name: garden-profile
description: Apply local owner defaults to new projects and approved migrations.
---

Respect project-specific instructions and preserve existing attribution.
Use only supplied public values. Omit unused links. Confirm reporting
channels before publication. Never copy this file into a project.

| Variable | Public value | Used in |
| --- | --- | --- |
| `{{STUDIO_NAME}}` | | Umbrella / attribution |
| `{{HUB_URL}}` | | README hero & link bar |
| `{{GITHUB_ORG}}` | | Shared / hub projects |
| `{{GITHUB_PERSONAL}}` | | Personal projects |
| `{{DISCORD_URL}}` | | Central community Discord |
| `{{SECURITY_EMAIL}}` | | `SECURITY.md` |
| `{{INFO_EMAIL}}` | | `ACCESSIBILITY.md`, general contact |
| `{{CONTACT_EMAIL}}` | | Direct maintainer contact |
| `{{LEGAL_EMAIL}}` | | `CODE_OF_CONDUCT.md`, legal |
| `{{COPYRIGHT_HOLDER}}` | | New project attribution |

## Stack preferences

List defaults for language selection, package managers, formatters, tests and
hosting here. Keep host prerequisites separate from project dependencies.
Use a root `justfile` for local and CI tasks. Add umbrella links only when
the destination helps users install, run or get support for this product.
