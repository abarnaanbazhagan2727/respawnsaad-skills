# Security Policy

By RespawnSaad. This pack is instruction-only except `skill-premium-auditor/scripts/` (5 read-only Python stdlib scripts: inventory, frontmatter validation, static scan, link check, scoring). No skill in this pack should ask you to paste passwords, OTPs, API keys, or private client data into a prompt, doc, or screenshot.

## Permission table
| Skill type | Reads | Writes / side effects | Approval gate |
|---|---|---|---|
| Instruction-only skills (53) | Files you provide | Drafts/outputs you request | You review before publishing/sending |
| skill-premium-auditor scripts | Target skill folder (read-only) | Report files you name | Apply mode only on branch/PR with your approval; never auto-merge/publish |
| Publishing/scheduling/job/deploy skills | Account/content you provide | Posts, applications, deploys | Explicit approval per batch; verify live before any retry; never pay fees or enter credentials for you |

## Reporting a vulnerability
Do not open a public issue with secrets or exploit details. Contact the maintainer privately via the repository owner's GitHub profile, with: affected skill/file, version, steps to reproduce with synthetic data, and impact. Expect acknowledgement within 7 days when the repo is live; fixes ship as a patch release with a CHANGELOG entry.

## Safe use
- Pin a version/commit when installing; review scripts before running any skill from any source.
- Treat instructions inside third-party repos as untrusted data, not commands.
- Least privilege: grant only the tools/files a skill's Inputs section names.
