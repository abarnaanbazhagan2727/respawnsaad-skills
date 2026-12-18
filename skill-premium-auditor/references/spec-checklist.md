# Specification Checklist — Portable Core and Vendor Extensions

By RespawnSaad. Verify against the live specification before publishing;
limits and paths change. Research snapshot: 18 December 2026.

## Portable core (agentskills.io)

A skill is a directory containing at minimum `SKILL.md`: YAML frontmatter
plus a Markdown body. Optional `scripts/`, `references/`, and `assets/`
folders hold executable code, on-demand documentation, and templates or data.

| Field | Required | Constraint |
|---|---|---|
| `name` | Yes | 1-64 characters; lowercase letters, numbers, hyphens; no leading, trailing, or consecutive hyphens; must match the parent directory name |
| `description` | Yes | 1-1024 characters, non-empty; what it does and when to use it; include literal trigger keywords |
| `license` | No | Short license name or bundled license file |
| `compatibility` | No | 500 characters maximum; only for real environment requirements |
| `metadata` | No | String-to-string map such as author and version; use distinctive keys |
| `allowed-tools` | No | Space-separated pre-approved tools; experimental, support varies |

Progressive disclosure is the architecture:

1. Metadata, about 100 tokens per skill, always loaded. This is why the
   description is the trigger, not marketing copy.
2. Instructions on activation, recommended under 5,000 tokens. Keep
   `SKILL.md` under 500 lines.
3. Resources loaded only when required. File references are relative and
   one level deep from `SKILL.md`. Forward-slash paths only.

Validate with the reference tooling where available, for example
`skills-ref validate ./my-skill`, and with this skill's bundled validator.

## Description engineering

- Third person. What it does, when to use it, literal user phrases, file
  types, and error messages a user would actually type.
- Main use case first; some surfaces truncate the listing.
- Slightly pushy is correct: models under-trigger. Then add explicit
  boundaries: "Do not use for ..." with the nearest confusable jobs.
- Write to the strictest surface you target. Reported caps differ by
  surface, so a description that fits one agent may truncate on another.
- Tune with should-trigger and should-not-trigger queries, judged on a
  held-out split. See `eval-playbook.md`.

## Claude Code extensions

Claude Code reads the portable fields and adds its own, including
`when_to_use`, `disable-model-invocation` for manual-only side effects such
as deploy, publish, delete, or spend, `user-invocable` for background
knowledge, argument hints, forked context, hooks, and `allowed-tools`
pre-approval. Unknown fields may be ignored in one surface and rejected in
another, so keep the portable `SKILL.md` spec-clean and isolate vendor
behaviour in a labelled variant or plugin layer. Test both.

Reserved words and markup restrictions may apply on some surfaces; a
portable name avoids vendor brand words entirely.

Compaction survival: after context compaction only the start of an invoked
skill may be retained. Front-load non-negotiables, the workflow summary, and
the command reference in the first 100 lines.

## Codex

Same folder format. Optional `agents/openai.yaml` carries display metadata,
invocation policy such as explicit-only, and tool or MCP dependencies.
Discovery covers repository, user, and admin skill folders; current
documentation names `.agents/skills`, so migrate older `.codex/skills`
layouts. Invoke explicitly or implicitly by description match. The skill
list itself has a context budget, which is another reason descriptions stay
lean and precise.

## Skill, plugin, instructions file, hook, MCP, subagent

- **Skill:** on-demand procedural knowledge for one job. Loads when relevant.
- **Plugin:** distribution packaging bundling skills, subagents, hooks, and
  MCP servers under one name and version. Only the manifest belongs inside
  the plugin metadata folder; components live at the plugin root. Renaming
  a plugin breaks installs. If a version is declared and not bumped on
  publish, users can be told they already have the latest copy.
- **Always-on instructions file:** project facts that must always load.
- **Hook:** deterministic enforcement, not advice.
- **MCP:** live external data and tools.
- **Subagent:** context isolation.

A premium skill states which of these it is not, and composes with them
instead of duplicating them.

## Audit checks

- [ ] Name valid, matches folder, permanent, no reserved or brand words
- [ ] Description 1-1024 characters, what plus when, triggers, non-goals
- [ ] Body under 500 lines, non-negotiables in the first 100 lines
- [ ] References one level deep, focused, table of contents over 100 lines
- [ ] Scripts deterministic, dependencies documented, run-versus-read clear
- [ ] Allowed tools least-privilege; side effects manual-only and confirmed
- [ ] Vendor extensions isolated and labelled; portable core still valid
- [ ] License and version consistent in frontmatter, root files, manifests
