# GitHub Listing Checklist — Premium Presentation

By RespawnSaad. Metadata hygiene helps strangers find and trust a skill.
It never substitutes for a sharp workflow people actually use, and top
repositories often carry few topics. Accuracy beats stuffing, always.

## Name, About, topics, website, social preview

- **Repository name** is searched by default and painful to change, because
  renames break install commands and bookmarks. Include the category or job
  words a stranger searches, unless an established brand already carries
  discovery. The skill folder name inside must separately satisfy the spec.
- **About description:** one standalone sentence, category plus outcome plus
  audience plus agents, keyword early, within the field limit. Formula:
  "[Category] skill for [agents] that [outcome], [differentiator]."
- **Topics:** maximum 20, lowercase letters, numbers, and hyphens, each at
  most 50 characters. Plain repository search matches name, description,
  and topics; README text needs an explicit readme search. Use 10-20
  accurate topics in four tiers and trim anything not literally true:
  category, job or domain, form or technology, audience or use case.
  Example tiers: `agent-skills`, `claude-code`, `codex`, `ai-agents`;
  the domain job; `skill-md`, `claude-plugin`; `developer-tools`,
  `automation`, `productivity`.
- **Website field:** documentation or landing page, linked both ways with
  descriptive anchors.
- **Social preview:** 1280x640, minimum 640x320, PNG, JPG, or GIF under
  1 MB. Skill name, one-line outcome, supported agents as text, install
  command, high contrast, readable at thumbnail size. Keep the source image
  in the repository so it is versioned, and reuse it as the README hero.

## README order

The first screen answers what, who for, proof, and one install command.

1. Hero: name, one-line pitch with the category word, banner image
2. Badges, five maximum, each answering a real question: installs, CI,
   latest release, license, agents supported. Never present install counts
   as security certification
3. Thirty-second install per agent, exact copy-paste commands, project
   versus global explained, update, pin, and uninstall included
4. Demo: real before-and-after or prompt-to-output, synthetic data labelled
5. Why, failure modes fixed, when to use and when not to use
6. What is inside: skill table with name, invocation type, one-line job,
   trigger examples
7. How it works: workflow, progressive disclosure, scripts and references map
8. Configuration, requirements, permissions, security model, telemetry and
   opt-out if any
9. Examples, edge cases, limitations
10. Evals summary and reproduction steps; compatibility matrix with agent,
    version, operating system, and date tested
11. Updating, versioning, migration notes, FAQ, troubleshooting
12. Contributing, support, security reporting, license, acknowledgements

Keep the root README focused and move depth into `docs/`.

## Repository layout

```text
<repo>/
  README.md  LICENSE  CHANGELOG.md  CONTRIBUTING.md
  CODE_OF_CONDUCT.md  SECURITY.md
  skills/<skill-name>/SKILL.md (+ scripts/ references/ assets/ evals/)
  .claude-plugin/plugin.json + marketplace.json   (if distributing a plugin)
  .github/workflows/  ISSUE_TEMPLATE/  pull_request_template.md
  docs/  examples/  assets/social-preview.png
  tests/
```

The plain `skills/<name>/SKILL.md` centre is what installers and most
directories discover reliably. A pack adds a catalog table and per-skill
documentation; same-job skills merge into one.

## License

No license means others may view and fork on GitHub but have no reuse
permission. MIT suits maximum adoption. Apache-2.0 adds an explicit patent
grant and is preferred by many companies. Copyleft is a deliberate
share-alike choice that lowers enterprise adoption. Declare the same SPDX
identifier in the root license file, frontmatter, manifests, and README.
If a skill is paid or proprietary, do not publish the full artefact in a
public permissive repository and expect scarcity; use open-core or keep the
paid artefact off GitHub. General information, not legal advice.

## Community health and support

Contributing guide with copy-paste setup, test, and review commands, plus
scope: what will not be accepted. Code of conduct with a real contact.
Security policy with private reporting and supported versions. Issue forms
for bugs, features, and skill-not-triggering reports that capture the prompt
and description. Pull-request template asking for summary, eval evidence,
and a changelog entry. Code owners, useful labels, discussions, and an
honest response-time expectation.

## Distribution consistency

GitHub is the source of truth. Every directory or marketplace listing
points back to the same repository, same name, same version. Some
directories list automatically from real installs with no submission form;
never fake installs to game a ranking. Paid marketplaces run their own
security scans and revenue terms; re-read current terms before submitting
and test across at least two agents first. Never maintain divergent copies
per marketplace.

## Legitimate growth only

Ship a narrow useful skill, thirty-second install, real demo, fast issue
responses, shareable release notes, contributor-friendly first issues, and
posts about the workflow rather than the pitch. Never buy or fake stars,
forks, installs, or telemetry; never stuff irrelevant topics; never copy
another skill without license and attribution; never spam awesome lists.
Trust is the asset. Everything else is decoration.
