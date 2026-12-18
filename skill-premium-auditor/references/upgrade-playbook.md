# Upgrade Playbook — Versioning, Releases, Periodic Maintenance

By RespawnSaad. A skill is a product with a public contract. Upgrades are
planned, evaluated, versioned, and announced, never silently swapped.

## Define the public contract first

Skill names, trigger behaviour, invocation type, input and output formats,
script command-line flags, configuration keys, and file paths. Everything
else is implementation and can change freely.

## Semantic versioning for skills

- **MAJOR:** incompatible change. Renamed or removed skill, changed output
  format, dropped agent support, new required permission.
- **MINOR:** backward-compatible feature, new skill, deprecation notice.
- **PATCH:** fix or wording that does not change the contract.
- `0.y.z` means anything may change. `1.0.0` promises a stable contract.
- Released versions and tags are immutable. Yank or supersede, never rewrite.
- Keep the version in one source of truth and sync every copy:
  frontmatter metadata, plugin manifest, marketplace entry, README badge,
  changelog. An unbumped declared version can strand users on an old copy.

## Changelog and releases

Human-written, newest first, Unreleased section on top, ISO dates, grouped
Added, Changed, Deprecated, Removed, Fixed, Security. Breaking changes
first, with migration steps. Version headings link to compare views. Keep
the changelog file even when GitHub Releases exist; it is portable and
reviewable in pull requests. Conventional commits or changesets may draft
entries; a human edits them.

## Deprecation

Announce in a MINOR release across README, changelog, and the skill body,
naming the replacement and the removal version. Keep it working for at
least one minor cycle. Remove only in a MAJOR release. Keep old tags
installable and pinnable.

## Per-change upgrade process

1. Issue or feedback arrives. Reproduce it with an eval prompt first.
2. Edit the smallest surface that fixes it: description, body, reference,
   or script. Same-job duplicates merge instead of multiplying.
3. Re-run trigger and task evals against the previous version. Blind A/B
   when quality is subjective.
4. Bump SemVer correctly. Add the changelog entry in the same change.
5. Pass CI gates: specification validation, plugin validation, script
   tests and lint, link check, secret and dangerous-pattern scan, clean
   install smoke test.
6. Human review and merge. Tag and publish release notes with highlights,
   migration steps, and score delta if re-graded.
7. Verify a clean install from the public commands. Announce. Watch issues
   and directory audits for seven days.

## Cadence

- **Weekly, about thirty minutes:** triage issues and pull requests, check
  security and dependency alerts, confirm CI is green, merge patch fixes.
- **Monthly:** minor release if changes accumulated, refresh examples and
  screenshots if output changed, confirm directory listings point at the
  current version, review should-not-trigger failures from real reports.
- **Quarterly, deep review:** re-run the full trigger and task eval suite on
  current models, re-read the specification and vendor documentation for
  field, limit, and path changes, re-test every claimed agent install,
  audit permissions, scripts, and network again, update the compatibility
  matrix dates, prune or merge overlapping skills, deprecate with notice,
  re-grade with the rubric, and publish the score delta.
- **Event-driven, immediate:** new model generation, specification or
  marketplace policy change, security advisory in scripts or dependencies,
  broken install path, directory audit flag. An exploitable security fix
  ships the same day with an advisory.

## Periodic checking without magic

A skill cannot schedule itself. The honest mechanism is scheduled CI that
runs read-only inventory, validation, scan, and link checks, then opens or
updates one drift issue diffing against the last evidence file. Model,
specification, and eval re-checks, and every edit, require a human-invoked
session. State this limit wherever periodic updating is promised.

## Never list

- Never change trigger or output contract silently in a patch.
- Never move or delete published tags.
- Never auto-merge AI-generated skill changes without human review and evals.
- Never auto-publish to marketplaces from an unreviewed scheduled job.
- Never fake stars, installs, telemetry, or demo results to look maintained.
- Never let a skill rot silently. Mark it unmaintained or archive it.
