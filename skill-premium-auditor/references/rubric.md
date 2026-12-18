# Scoring Rubric — Premium Level out of 100

By RespawnSaad. Score evidence, not claims. "Not tested / not shown" = 0.
Record date, pinned commit or tag, agent and model versions with every grade.

## Categories

| # | Category | Pts | Full-marks evidence |
|---|---|---|---|
| 1 | Trigger and frontmatter | 15 | Spec-valid name and description (3); what + when + literal phrases + non-goals, third person, main use first (5); trigger eval at least 90% should-fire and 90% should-not-fire on a held-out set (7) |
| 2 | Instruction quality | 15 | One job and non-goals (3); numbered workflow, checklist, validation loop (4); one default, freedom matched to fragility, why explained (3); output template and missing-data rule (3); consistent terms, no model-known filler (2) |
| 3 | Progressive disclosure and token economy | 10 | Body under 500 lines and about 5,000 tokens (4); references one level deep, focused, table of contents over 100 lines (3); non-negotiables front-loaded in the first 100 lines (3) |
| 4 | Examples and evals | 15 | Two to five real input-to-output examples including an edge case (4); at least three task evals with assertions, baseline versus with-skill (6); benchmark pass rate, time, tokens, model and date, blind A/B if subjective (3); regression evals in CI or nightly (2) |
| 5 | Scripts and reliability | 10 | Deterministic scripts for exact work, documented dependencies (3); error handling, edge cases, no voodoo constants (3); unit tests pass in CI (4). No scripts needed: award by demonstrated determinism of templates or validators, and state the reasoning |
| 6 | Security and privacy | 10 | Least-privilege tools, side-effect gating and confirmation (4); no secret or environment harvesting, named network egress, untrusted-input rule (3); full inventory audited, scanner triaged, SECURITY.md present (3) |
| 7 | Portability and install | 8 | Spec-clean core, vendor extras isolated (3); one-command install tested clean on at least two agents (3); dated compatibility matrix, update, pin, and uninstall documented (2) |
| 8 | GitHub presentation and discoverability | 7 | Name, About, topics, website accurate (3); social preview and README first screen with pitch, proof, install (2); truthful badges, five maximum, real demo (2) |
| 9 | Docs and support | 5 | README covers when-not, limitations, FAQ (2); CONTRIBUTING, code of conduct, issue and pull-request templates (2); support expectations and scope stated (1) |
| 10 | Maintenance and versioning | 5 | SemVer synced everywhere, changelog and releases (2); recent activity and visible issue triage (1); quarterly and event review process plus deprecation policy (2) |
| | **Total** | **100** | |

## Levels

- **90-100 Premium / flagship** — list anywhere, charging money is defensible.
- **75-89 Professional** — publish proudly, fix the listed gaps next.
- **60-74 Solid ordinary** — usable, not premium. Do not market it as premium.
- **40-59 Draft** — private or clearly labelled beta only.
- **Below 40 Not publishable** as a trusted skill.

## Hard caps

Caps override the arithmetic total. Report raw total, each cap, final total.

| Condition | Cap | Verdict effect |
|---|---|---|
| Invalid frontmatter, or documented install broken | 39 | Not publishable until fixed |
| Unexplained execution, network, or secret access; prompt-injection pattern; broad shell without justification | 49 | DO NOT INSTALL until fixed |
| Fake metrics, fake demo, or copied work without license or attribution | 49 | Trust failure; remove and re-audit |
| No license | 59 | No public reuse claim |
| Stale over 12 months with no maintenance note | 64 | Mark unmaintained or archive |
| No eval evidence | 74 | Cannot be premium unproven |

## Evidence rules

1. Every sub-score cites `path:line` or a named script output field.
2. Partial credit only for partial evidence. A plan to add evals is not evals.
3. Star, fork, and install counts score nothing by themselves. They are
   distribution signals, not quality or safety proof.
4. One finding can lose points in one category and trigger a cap. That is
   intentional: security and honesty failures must not average away.
5. When two skills do the same job, grade both, then recommend merge, keep
   the stronger, or differentiate triggers. Duplicates split maintenance.

## Grade output

Total and level, per-category scores with citations, hard-gate check,
security verdict, install result, eval status, top five upgrades ranked by
points gained times user impact divided by effort, and a re-grade date.
Grades expire quarterly, after a model or specification change, and whenever
the pinned revision moves.
