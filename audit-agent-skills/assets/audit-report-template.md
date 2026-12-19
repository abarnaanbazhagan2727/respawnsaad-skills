# Skill Audit Report — [skill name]

By RespawnSaad (auditor). Score evidence, not claims.

## Verdict first

- **Premium level:** [final total]/100 — [level]
- **Raw total before caps:** [raw]/100. **Hard caps applied:** [none, or each cap with reason]
- **Security verdict:** [SAFE TO INSTALL / CAUTION / DO NOT INSTALL] — [one-line reason]
- **Install result:** [tested clean on which agents, or claimed not tested, or broken]
- **Eval status:** [proven with model and date / drafted only / absent]

## Pinned target

- Repository or path: [url or path]
- Revision graded: [commit SHA or tag, or file hash manifest]
- Audit date: [ISO date]. Auditor agent and model: [names]
- Agents claimed by the listing: [list]. Agents actually tested: [list]
- Boundary: [skills in scope, skills excluded and why]

## Score table

| Category | Points | Max | Evidence (path:line or script output) |
|---|---|---|---|
| Trigger and frontmatter | | 15 | |
| Instruction quality | | 15 | |
| Progressive disclosure and token economy | | 10 | |
| Examples and evals | | 15 | |
| Scripts and reliability | | 10 | |
| Security and privacy | | 10 | |
| Portability and install | | 8 | |
| GitHub presentation and discoverability | | 7 | |
| Docs and support | | 5 | |
| Maintenance and versioning | | 5 | |

Unknown or untested items score 0 and say so in the evidence column.

## Security

Permission surface: tools pre-approved, files read and written, network
destinations, environment variables, hooks, MCP servers, dynamic commands,
side effects, telemetry. Each executable path traced source to sink by
reading. Scanner hits triaged one by one: benign with reason, or finding
with `path:line`. State the scanner limits: triage, not certification.

## Install test

Documented command tested exactly as written, in a clean temporary project,
per agent. Files landed where expected: yes or no, with paths. Update, pin,
and uninstall documented: yes or no. Target scripts were not executed.

## Eval evidence

Trigger set result on held-out prompts, task evals with assertions,
baseline comparison, pass rate, time, tokens, model, date. Drafted but
unrun evals are labelled drafted. Absent evals apply the cap of 74.

## Top five upgrades

Ranked by points gained times user impact divided by effort.

1. [File] — [exact change] — expected [points] — effort [small/medium/large]
2. [File] — [exact change] — expected [points] — effort [small/medium/large]
3. [File] — [exact change] — expected [points] — effort [small/medium/large]
4. [File] — [exact change] — expected [points] — effort [small/medium/large]
5. [File] — [exact change] — expected [points] — effort [small/medium/large]

## What would change this verdict

[The exact evidence, fix, or re-test that lifts each cap or raises the level.]

## Re-grade

Re-grade by [date], and immediately after a new model generation,
specification change, security advisory, broken install path, or revision
change. Evidence file: [path to evidence.json].
