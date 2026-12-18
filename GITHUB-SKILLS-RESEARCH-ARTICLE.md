# Publishing Premium AI Agent Skills on GitHub

## The complete research article: audit, grade, upgrade, and keep skills premium over time

By RespawnSaad

> A premium skill is not a long prompt in a pretty repository. It is a tested, portable, least-privilege product: a trigger description that fires exactly when it should, a lean `SKILL.md` body with progressive disclosure, deterministic scripts for exact work, evals proving it beats no skill, a one-command install for every major agent, honest GitHub metadata, versioned releases, and a maintenance loop that re-tests it when models, specifications, and dependencies change.

## How to use this article

1. **Publishing a new skill?** Start with sections 1, 4, 5, and the checklist in section 8.
2. **Grading an existing skill?** Use the 100-point rubric and hard caps in section 9. Score evidence, never claims.
3. **Upgrading over time?** Follow the weekly, monthly, quarterly, and event-driven process in section 10.
4. **Want this done repeatably?** Use the companion `skill-premium-auditor` skill described in section 11. It applies this article as a read-only audit first, then proposes prioritised upgrades, and only applies changes after explicit approval on a branch or pull request.
5. **Checking a fact?** Counts, prices, marketplace terms, and agent support move quickly. Every figure below is a dated snapshot. Re-verify live before pricing, publishing, or promising support.

## Contents

- Summary
- 1. Official specifications: Agent Skills, Claude, Codex
- 2. Top GitHub skill repositories compared
- 3. Marketplaces and directories: listing requirements
- 4. GitHub professional publishing
- 5. Premium versus ordinary, common flaws, and uniqueness
- 6. Discoverability, SEO, and legitimate growth
- 7. Maintenance, versioning, deprecation, and quality gates
- 8. Complete checklist for a premium listing
- 9. Scoring rubric: grade a skill out of 100
- 10. Upgrade and update process
- 11. Blueprint: one meta-skill that audits, grades, and updates
- Evidence limits
- Sources
- Appendix: applying this article to a skill pack

---

**Research date:** 18 December 2026 (PKT). **Evidence basis:** official Agent Skills specification and Claude Code plugin docs, skills.sh FAQ, Agensi creator guide, GitHub-topic/SEO documentation summaries, security/eval guides, and live reads of three top repositories on 18 Dec 2026. Everything else is `index` (search-result) evidence with its own check date stated where known. Star/install/agent counts move daily — treat every count as a dated snapshot, not a permanent fact.

> **One-sentence thesis:** A premium skill is not a long prompt in a pretty repo. It is a *tested, portable, least-privilege product*: a trigger description that fires exactly when it should, a lean `SKILL.md` body with progressive disclosure, deterministic scripts for exact work, evals proving it beats no-skill, a one-command install for every major agent, honest GitHub metadata, versioned releases, and a maintenance loop that re-tests it when models, specs, and dependencies change.

---

## Summary

1. **The format is now an open standard.** Anthropic introduced Skills in Oct 2025 and released the format as the Agent Skills open standard at agentskills.io in Dec 2025; Claude Code, Codex, Cursor, Copilot, Gemini CLI and dozens of other agents read the same `SKILL.md` folder. Write to the portable spec first, add vendor extensions second, and isolate them so they cannot break other agents.
2. **The description is the product's trigger, not its marketing copy.** Only `name` + `description` (~100 tokens/skill) are loaded at startup; the body loads on activation. A vague description is the #1 failure mode: the skill never fires, or fires for everything.
3. **Distribution is multi-channel, GitHub is the source of truth.** The same repo should support: `npx skills add owner/repo` (skills.sh/Vercel CLI), Claude Code plugin marketplace install, Codex/other-agent paths, and manual copy. skills.sh has *no submission form* — listing happens automatically via anonymous install telemetry. Paid distribution is a separate channel (e.g. Agensi, 70% to creator at time of reading).
4. **Top repos win on methodology + audience + install breadth, not metadata stuffing.** Live on 18 Dec 2026: `mattpocock/skills` 351.9k stars with no visible topics; `obra/superpowers` 340.3k stars, 8 topics, MIT, multi-harness plugins, releases; `anthropics/skills` 209.3k stars, 1 topic, no root LICENSE. Metadata hygiene helps strangers find and trust you; it does not substitute for a sharp, opinionated workflow people actually use.
5. **Premium = proven.** Anthropic's own `skill-creator` runs with-skill vs baseline subagents, grades assertions, benchmarks pass-rate/time/tokens, and tunes the description on should/should-not-trigger queries. If you cannot show that evidence, you have an ordinary skill with premium packaging.
6. **Security is a hard gate, not a category you can average away.** Skills run with the agent's permissions; bundled scripts, hooks, MCP configs, `allowed-tools`, and dynamic `` !`command` `` injection are the blast radius. Published audits in 2026 found large minorities of public skills with flaws — a premium listing must be auditable line-by-line.
7. This report delivers: (§2) comparison table of top repos, (§8) complete premium-listing checklist, (§9) 100-point scoring rubric with levels and hard gates, (§10) upgrade/update process, (§11) blueprint for ONE meta-skill (`skill-premium-auditor`) that audits, grades, suggests upgrades, and — via scheduled CI, not magic — re-checks periodically.

---

## Findings

### 1. Official specs: Agent Skills, Claude, Codex

#### 1.1 The portable core (agentskills.io) — verified live 2026-12-18
Source: https://agentskills.io/specification (`verified live`)

A skill is a directory containing at minimum `SKILL.md` (YAML frontmatter + Markdown body):

```text
skill-name/
├── SKILL.md        # Required: metadata + instructions
├── scripts/        # Optional: executable code
├── references/     # Optional: documentation loaded on demand
├── assets/         # Optional: templates, images, data files
└── ...             # Any additional files
```

| Field | Required | Constraint |
|---|---|---|
| `name` | Yes | 1–64 chars; lowercase letters, numbers, hyphens; no leading/trailing/consecutive hyphens; **must match parent directory name** |
| `description` | Yes | 1–1,024 chars, non-empty; what it does **and** when to use it; include trigger keywords |
| `license` | No | Short license name or bundled license file |
| `compatibility` | No | ≤500 chars; only if real environment requirements (product, packages, network) |
| `metadata` | No | String→string map (e.g. `author`, `version`); use distinctive keys |
| `allowed-tools` | No | Space-separated pre-approved tools, e.g. `Bash(git:*) Bash(jq:*) Read`; **experimental, support varies** |

Body: no format restrictions; recommended sections are step-by-step instructions, input/output examples, common edge cases. **Progressive disclosure** is the architecture: (1) metadata ~100 tokens always loaded, (2) instructions <5,000 tokens recommended on activation — keep `SKILL.md` **under 500 lines**, (3) resources loaded only when required. File references must be relative and **one level deep** from `SKILL.md`. Validate with the reference library: `skills-ref validate ./my-skill`.

Anthropic adds constraints the open spec does not: `name` may not contain reserved words `anthropic`/`claude`, and neither field may contain XML tags (index: https://auxfirst.com/news/skill-md-agent-skills.html ; https://skillcritic.com/learn/skill-md-format/). History: format published by Anthropic 16 Oct 2025, released as open standard 18 Dec 2025 (same sources).

#### 1.2 Claude Code extensions — powerful, non-portable
Claude Code reads the six spec fields and adds its own, e.g. `when_to_use` (appended to description; combined text truncated at **1,536 chars** in the skill listing — put the main use case first), `disable-model-invocation: true` (manual `/name` only — use for side effects like deploy/publish/delete/spend), `user-invocable: false` (background knowledge), `argument-hint`/`arguments`, `context: fork` + `agent`, `hooks`, `allowed-tools` (pre-approval, does not restrict what exists). Unknown fields are ignored in Claude Code but **rejected** on claude.ai upload / Skills API, which accept only the six spec fields (index: https://www.appmorphy.com/blog/skill-md-explained , checked 8 Dec 2026; https://3dai.in/guides/skill-md-best-practices). Description caps differ by surface — one guide reports 200 chars on claude.ai, 1,024 in the API/spec, 1,536 in Claude Code listing, and advises writing to the strictest surface you target (index: https://www.theorbitalway.com/guides/skills/skills-best-practices/ , checked 13 Dec 2026). **Premium rule:** keep the portable `SKILL.md` spec-clean; put Claude-only behaviour in a clearly-labelled variant or plugin layer, and test both. Install paths: project `.claude/skills/<name>/`, personal `~/.claude/skills/<name>/`.

Compaction survival: after context compaction only the start of an invoked skill may be retained, so front-load non-negotiables, workflow summary, and command reference in the first ~100 lines (index: https://github.com/souliane/skills/blob/HEAD/ac-reviewing-codebase/references/skill-authoring-best-practices.md ; https://learn-ai-seven-vert.vercel.app/tools/agent-skills/write-a-skill/).

#### 1.3 Codex (OpenAI)
Same folder format; optional `agents/openai.yaml` for display metadata, invocation policy (`allow_implicit_invocation: false` = explicit-only), and tool/MCP dependencies. Discovery: repo `.agents/skills` (cwd up to repo root), user `$HOME/.agents/skills`, admin `/etc/codex/skills`, plus bundled system skills (`$skill-creator`, `$skill-installer`). Invoke explicitly with `$name` or `/skills`, or implicitly by description match. Progressive disclosure with a context budget for the skill list (reported default ~2% of context). Note the migration: launch-era `.codex/skills` vs current `.agents/skills` — current docs name `.agents/skills`; move skills there (index: https://vlad.devmand.com/articles/codex-skills , checked 10 Nov 2026; https://www.excellent.so/guides/codex-skills , checked 13 Dec 2026; https://letsweft.com/codex-skills , checked 16 Dec 2026).

#### 1.4 Skill vs plugin vs AGENTS.md/CLAUDE.md vs MCP vs hook
- **Skill** = on-demand procedural knowledge/workflow for one job. Loads when relevant.
- **Plugin** = packaging that bundles skills + subagents + hooks + MCP servers under one name/version for distribution. `.claude-plugin/plugin.json` (only `name` required, kebab-case, permanent — renaming breaks installs), components at plugin root (`skills/`, `agents/`, `hooks/hooks.json`, `.mcp.json`) — **only `plugin.json` (and `marketplace.json`) goes inside `.claude-plugin/`**; skills become `/plugin-name:skill-name`. Distribute via your own marketplace (`.claude-plugin/marketplace.json` in a git repo; users run `/plugin marketplace add owner/repo` then `/plugin install name@marketplace`) or Anthropic's directory (paid claude.ai plan to submit; auto-updates after publish). Validate: `claude plugin validate --strict ./your-plugin`. **Version footgun:** if you set `version` in `plugin.json` and push without bumping it, users are told they are already on the latest version and keep the old copy; omitting `version` lets the commit SHA drive updates (index: https://code.claude.com/docs/en/plugins/publish ; https://aiweekly.app/en/blog/claude-code-plugins/ , checked 11 Dec 2026).
- **AGENTS.md/CLAUDE.md** = always-on project facts. **Hook** = deterministic enforcement. **MCP** = live external data/tools. **Subagent** = context isolation. A premium skill states explicitly which of these it is *not*, and composes with them instead of duplicating them.

### 2. Top GitHub skill repos — comparison

Live reads 2026-12-18 (`verified live`): https://github.com/anthropics/skills · https://github.com/obra/superpowers · https://github.com/mattpocock/skills . Other rows are dated index snapshots (5–16 Dec 2026) — see Sources. Star counts differ between snapshots because they move daily; that disagreement is expected, not an error.

| Repo | Type / best for | Stars (dated) | License | Install (README) | Structure signals | Lesson |
|---|---|---|---|---|---|---|
| mattpocock/skills | Small composable engineering skills | 351.9k live 18 Dec; 340k+ 16 Dec index | MIT | Plugin (self-updating) vs skills.sh copy, per-agent collapsible sections; `/setup-matt-pocock-skills` once per repo | `skills/ docs/ scripts/ .claude-plugin/ .changeset/`, CHANGELOG, CONTRIBUTING, GLOSSARY, SCOPE, website in About, **no visible topics**, v1.3.2 release | Positioning (“Skills for Real Engineers… not vibe coding”), failure-mode storytelling, setup skill, newsletter/audience flywheel |
| obra/superpowers | Opinionated spec→plan→TDD methodology framework | 340.3k live 18 Dec; 335k 9 Dec index | MIT | `/plugin install superpowers@claude-plugins-official` + own marketplace + per-harness installs (Codex, Cursor, Gemini, Copilot, OpenCode, Pi, Hermes, Muse…) | Per-harness plugin dirs (`.claude-plugin`, `.codex-plugin`, `.cursor-plugin`…), `skills/ hooks/ tests/ docs/`, RELEASE-NOTES, CODE_OF_CONDUCT, 8 topics, 40 tags, v7.1.0, Sponsor, Discord, commercial services | One methodology, every harness; mandatory-workflow framing; eval harness (`superpowers-evals`/Quorum); version-sync script |
| anthropics/skills | Official reference + docx/pdf/pptx/xlsx | 209.3k live 18 Dec; 206k 9 Dec index | Per-skill, many Apache-2.0; **no root LICENSE visible** | `/plugin marketplace add anthropics/skills` → `/plugin install document-skills@anthropic-agent-skills` | `.claude-plugin/ skills/ spec/ template/`, skills.sh badge (4.3M), 1 topic (`agent-skills`), 0 tags, disclaimer | Authority + template + spec in-repo; even the official repo is *not* a GitHub-hygiene exemplar — do not copy its metadata gaps |
| affaan-m/ECC | Full agent kit: skills, subagents, commands, hooks, memory | ~320k 9 Dec index | MIT | `/plugin marketplace add https://github.com/affaan-m/ECC` → `/plugin install ecc@ecc` | ~1,068 SKILL.md files (1 Nov index) | Breadth/system, not single skill |
| addyosmani/agent-skills | Full lifecycle define→plan→build→verify→review→ship | 120k+ 16 Dec index | MIT | Plugin folders for Claude/Codex/Gemini/OpenCode | `evals/` directory — rare and valued | Shipping evals is a differentiator |
| nextlevelbuilder/ui-ux-pro-max-skill | Design-system generation for UI | ~159–160k Dec index | MIT | `/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill` | Single-domain depth | Vertical depth beats generic breadth |
| ComposioHQ/awesome-claude-skills | Installable collection + links | 81,028 on 5 Dec index | Apache-2.0 noted in README | In-repo SKILL.md files (864) | Huge PR backlog (1,646 open, 0 merged/30d at snapshot) | Scale without maintenance decays trust |
| sickn33/agentic-awesome-skills | Mega-pack catalog | 50,846 on 5 Dec index | MIT | CLI-pickable skills (README lists 3,288+) | 294 merged PRs/30d at snapshot | Active curation/maintenance is visible signal |
| VoltAgent/awesome-agent-skills | Link directory, official-team skills | 37,803 on 5 Dec index | MIT | Links only (1,000+ entries) | 80 merged PRs/30d | Being listed here is distribution |
| hesreallyhim/awesome-claude-code | Ecosystem link directory | 59,409 on 5 Dec index | Not detected | Links only | Actively maintained | Awesome-list placement = legitimate discovery |
| vercel-labs/agent-skills + vercel-labs/skills | Vercel skills + the `skills` CLI itself | — (CLI is infrastructure) | — | `npx skills add vercel-labs/agent-skills --skill web-design-guidelines` | `find-skills` top of skills.sh leaderboard (4.7M installs, 8 Dec index) | The installer is also a skill — meta-distribution |

Sources for index rows: https://git-homed.org/best/ai-agent-skills (updated 16 Dec 2026), https://linkly.ai/blog/awesome-claude-skills (data 5 Dec 2026), https://ismailblogger.com/blog/best-claude-skills-github/ (checked 9 Dec 2026), https://www.devopsschool.com/blog/top-50-github-repositories-containing-claude-code-agent-skills/ (research 1 Nov 2026).

**Patterns that actually recur at the top:** (1) a named methodology or failure-mode narrative, not “collection of prompts”; (2) install breadth — plugin + skills.sh + manual, per agent, copy-paste exact; (3) a setup/router skill (`setup-*`, `using-*`, `ask-*`) that configures the user's repo once; (4) user-invoked vs model-invoked separation; (5) releases/tags/changelog or changeset flow; (6) community surface (Discussions/Discord/newsletter/sponsor/commercial support); (7) tests/evals for behaviour, not just lint. **Anti-patterns at scale:** mega-packs with thousands of mirrored SKILL.md files, stale awesome lists with 900+ open PRs, no license detection, no maintenance signal.

### 3. Marketplaces & directories — listing requirements

| Channel | Model | How you get listed | Install | Money | Notes |
|---|---|---|---|---|---|
| **skills.sh** (Vercel, launched 20 Jan 2026) | Directory + leaderboard, **not a registry/host** — listings point to your GitHub repo | **No submission.** “Skills appear on the leaderboard automatically through anonymous telemetry when users run `npx skills add <owner/repo>`” (FAQ). A genuine test install from a clean project verifies discovery; do not fake installs to game ranking | `npx skills add owner/repo[@skill] [-a claude-code codex cursor] [-s skill] [-g] [-y] [--copy]`; Node ≥22.20; project installs recorded in `skills-lock.json`, restore with `npx skills install`; update with `npx skills update`; opt out `DISABLE_TELEMETRY=1` | Free | Ranks All Time/Trending/Hot by installs (counts installs, not use/quality); third-party security audits shown; packs need Vercel sign-in. Agent support counts vary by date (38+ → 75+ → 79 in Dec sources) — verify current CLI `--help` |
| **Claude plugin marketplaces** | JSON catalog in a git repo | Own marketplace: publish `.claude-plugin/marketplace.json`. Anthropic directory: submit from paid claude.ai plan. Official marketplace takes no portal submissions | `/plugin marketplace add owner/repo`, `/plugin install name@marketplace` | Free (your own terms) | Reserved marketplace names blocked (e.g. `claude-plugins-official`, `anthropic-marketplace`, `agent-skills`, anything pretending to be official) |
| **Agensi** | Curated paid marketplace; skills served via agent/MCP connection, not downloadable files; buyer-specific licence identifier | Account → Creator Mode → zip with valid `SKILL.md` frontmatter → submit → **8-point security scan** (structure, file types, dangerous commands, secrets, env harvesting, network, obfuscation, prompt injection) + AI/human review, typically 24–48h. Paid needs Stripe Connect or Zoneless (USDC) | Inside connected agents (Claude, ChatGPT, Claude Code, Codex, Cursor…) | **Creator keeps 70%** (current creator guide); pricing guidance: free = utility/reputation, $5–15 single-purpose saving 15–30 min/use, $20–50 deep domain expertise; one-time or subscription. Older mirrored guide says 80% — **conflict resolved in favour of the current agensi.io guide; re-verify before pricing** | Free listings build reputation/traffic to paid; test across ≥2 agents before submitting |
| **ClawHub** (OpenClaw) | Author-published registry with versions/changelogs/tags | Sign in, package & publish (`clawhub publish`); multi-engine security review; does not auto-crawl GitHub | `npx clawhub@latest install <skill>` | Free/registry terms | Official for OpenClaw; had a Jan 2026 malware campaign — security review exists for a reason |
| **SkillsMP** | Search-engine directory auto-indexing public GitHub `SKILL.md` files | Automatic crawl; no installer of its own | ZIP download / copy command | Free | Scale claims vary wildly by source/date (425k+ to ~4.5M indexed) — counting methods differ; treat as long-tail discovery, not endorsement |
| **agentskill.sh, LobeHub Skills, Tencent SkillHub, Tessl, SkillHub** | Mixed: submit-form import (agentskill.sh `/submit` → Analyze & Import + security scan), polished catalogs, hybrid sync, publish-and-version registry (Tessl: `.tessl-plugin/plugin.json`, lint/review, `tessl plugin publish`, grading of behaviour change) | Varies | Varies (`/learn @owner/repo`, `tessl install workspace/skill`, market CLIs) | Mostly free | Fragmented landscape; one clean `skills/<name>/SKILL.md` layout serves most. Verify each platform's current terms before investing |

Sources: https://www.skills.sh/docs/faq ; https://www.genaibrief.com/tools/skills-sh-npx-skills-add/ (commands run 28 Oct 2026); https://skillkey.org/tutorials/npx-skills-add (CLI 1.10.1 checked 6 Dec 2026); https://ragspaces.com/blog/publish-skill-to-skills-sh-and-tessl (read 8 Dec 2026); https://www.agensi.io/learn/how-to-sell-skills-on-agensi ; https://www.agensi.io/sell ; https://linkly.ai/blog/agent-skills-marketplaces (data 9 Dec 2026); https://www.kdnuggets.com/top-5-agent-skill-marketplaces-for-building-powerful-ai-agents .

**Premium distribution rule:** GitHub repo is canonical; every directory listing must point back to the same repo, same name, same version. Never maintain divergent copies per marketplace — sync from the repo or do not list.

### 4. GitHub professional publishing

#### 4.1 Name, description, topics, website, social preview
- **Repo name** is searched by default and hard to change later (renames break install commands/bookmarks). Include the category word a stranger searches (`<domain>-<job>-skill`, `agent-skills-for-<x>`) unless you already have brand/audience. Skill folder/`name` inside must separately satisfy the spec and match its directory.
- **About description** (≤350 chars in the field; write one sentence that stands alone): category + outcome + audience + agents, keyword in first ~60 chars because Google builds the result title as `owner/repo: About description`. Formula: `[Category] skill for [agents] that [outcome] — [differentiator].` Example: `Agent skill for Claude Code & Codex that audits GitHub skills, grades premium level, and plans upgrades with evals.`
- **Topics:** max **20**, lowercase letters/numbers/hyphens, ≤50 chars each. Plain GitHub repo search matches only **name + description + topics** (README only with `in:readme`). But evidence check: top repos carry 0–8 topics, and one analysis warns 5–10 accurate topics beat 20 loose ones; another SEO guide says fill all 20. **Synthesis:** use 10–20 *accurate* topics in four tiers, never irrelevant stuffing (it misleads users and topic pages):
  - Tier 1 category: `agent-skills`, `claude-code`, `codex`, `ai-agents`, `skills`
  - Tier 2 job/domain: e.g. `code-review`, `seo-audit`, `pdf-processing`
  - Tier 3 form/tech: `skill-md`, `claude-plugin`, `python`, `cli`
  - Tier 4 audience/use-case: `developer-tools`, `productivity`, `automation`
  Worked 20 for a meta-audit skill: `agent-skills, claude-code, codex, ai-agents, skill-md, claude-plugin, skill-audit, code-review, quality-assurance, evals, prompt-engineering, developer-tools, automation, github, open-source, ai-coding, cursor, gemini-cli, copilot, productivity` — trim any that are not literally true.
- **Website field:** docs/landing page (mattpocock uses `aihero.dev/skills`). Link repo ↔ site both ways with descriptive anchors.
- **Social preview:** Settings → Social preview, **1280×640** (min 640×320), PNG/JPG/GIF <1 MB. Design: skill name, one-line outcome, agent logos/names as text, install command, high contrast, readable at thumbnail size. Also reuse as README hero (keep a source file, e.g. `assets/social-preview.png`, in-repo so it is versioned).
Sources: https://codetrendy.com/blog/github-repository-topics-description-search ; https://tools.gingiris.com/blog/2026/12/08/github-seo/ ; https://orviqa.dev/blog/github-repository-seo (README-benchmark data 9 Dec 2026: topics/homepage correlate with size — correlation, not proven causation).

#### 4.2 README = landing page + install manual + trust document
First screen must answer: what, who for, proof (screenshot/GIF/terminal output), one install command. Recommended order:
1. Hero: name, one-line pitch with category word, social-preview/banner image
2. Badges row (max ~5, each answering a real question: skills.sh installs, CI status, latest release, license, agents supported). Never present install counts as security certification.
3. 30-second install per agent (collapsible `<details>` per agent like mattpocock; exact commands: `npx skills add`, plugin marketplace, manual copy paths, pinned-commit option)
4. Demo: before/after, example prompt → output (real, not mocked; label synthetic data)
5. Why / failure modes it fixes; when to use / **when NOT to use**
6. What's inside: skill table (name, invocation type, one-line job, trigger examples)
7. How it works: workflow diagram/steps, progressive disclosure, scripts/references map
8. Configuration/setup skill, requirements (`compatibility`), permissions & security model (tools, network, files touched, telemetry + opt-out)
9. Examples (3–5 input→output), edge cases, limitations
10. Evals/results summary + how to reproduce; compatibility matrix (agents × versions × tested date)
11. Updating / versioning / migration notes; FAQ/troubleshooting
12. Contributing, support, security reporting, license, acknowledgements, commercial support if any
README is read from `.github/`, then root, then `docs/`, truncated after 500 KiB — keep root README focused, move depth to `docs/`.

#### 4.3 Repo layout (single skill vs pack)
```text
# Single premium skill repo
<repo>/
├── README.md  LICENSE  CHANGELOG.md  CONTRIBUTING.md  CODE_OF_CONDUCT.md  SECURITY.md
├── skills/<skill-name>/SKILL.md (+ scripts/ references/ assets/ evals/)
├── .claude-plugin/plugin.json + marketplace.json   # Claude distribution
├── .github/workflows/ci.yml, ISSUE_TEMPLATE/, pull_request_template.md, CODEOWNERS, FUNDING.yml (optional)
├── docs/ examples/ assets/social-preview.png
└── tests/ (script tests) 
# Pack/monorepo: skills/<each-skill>/… + a catalog table + per-skill README or docs page.
```
The boring `skills/<name>/SKILL.md` centre is what skills CLI discovery, Tessl, and most directories find reliably (CLI also searches root, `.agents/skills/`, `.claude/skills/`, other agent folders; `--full-depth` searches all subdirectories).

#### 4.4 LICENSE
No license = others may view/fork on GitHub but have no reuse permission. **MIT** = shortest, keep notices, silent on patents — default for maximum adoption (most top skill repos). **Apache-2.0** = permissive + explicit patent grant/retaliation termination, state changes, NOTICE handling, no trademark grant — preferred by companies/patent-sensitive work (Anthropic's open skills). Copyleft (GPL/AGPL) only if you deliberately want share-alike and accept lower enterprise adoption. Dual `MIT OR Apache-2.0` is an option. Declare SPDX id consistently in root `LICENSE`, frontmatter `license:`, `plugin.json`/package metadata, README badge. If paid/proprietary (Agensi-style), do **not** put the full skill in a public MIT repo and expect scarcity — use open-core (free skill, paid data/API/support) or keep paid artefact off GitHub. This is general information, not legal advice. Sources: https://codetrendy.com/blog/choose-open-source-license ; https://openresource.dev/guide/licensing/choosing-a-license .

#### 4.5 Community health, support, governance
GitHub recognises community health files (root/`.github/`/`docs/`, precedence `.github` > root > `docs`): `CONTRIBUTING.md` (setup/test/review as copy-paste commands; state scope — what you will *not* accept, cf. mattpocock `SCOPE.md`/`.out-of-scope`), `CODE_OF_CONDUCT.md` (Contributor Covenant + real contact), `SECURITY.md` (private vulnerability reporting, supported versions), issue forms (bug: version/agent/steps/expected; feature; skill-not-triggering template with prompt + description), PR template (summary, eval evidence, changelog entry), `CODEOWNERS`, labels (`good first issue`, `triggering`, `security`), Discussions enabled, response-time expectation stated honestly. Source: https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file ; https://saizulamin.com/open-source-project-contributor-friendly/ .

#### 4.6 Testing, validation, CI quality gates
Minimum premium CI on every PR: (1) frontmatter/spec validation for every `SKILL.md` (`skills-ref validate`, YAML parse, name=dirname, length caps); (2) `claude plugin validate --strict` if plugin; (3) script unit tests + lint (shellcheck/ruff/etc.), no network in tests; (4) link check (README/docs/references), markdown lint; (5) secret scan + dangerous-pattern scan; (6) install smoke test in a clean temp dir via the documented command, assert files land in expected agent paths; (7) eval suite (see §5) on release branches/nightly, not necessarily every PR if model calls are costly — but record model, date, pass-rate. Pin action versions, least-privilege `permissions:` in workflows, Dependabot for script dependencies.

### 5. What makes a skill premium vs ordinary; common flaws; uniqueness

**Ordinary:** vague description (“Helps with PDFs”), one giant SKILL.md essay, menu of options with no default, restates what the model already knows, no examples, no negative triggers, untested, broad `allowed-tools: Bash`, no license/version, README = title + “install by copying”, stale within a model generation.

**Premium (synthesis of Anthropic best practices + skill-creator + top-repo patterns):**
1. **One job, composable.** Focused skills compose; mega-skills mis-trigger. State non-goals.
2. **Description engineered as trigger:** third person, what + when, literal user phrases/file types/error messages, main use first, slightly “pushy” because models under-trigger, plus explicit “Do not use for…” boundaries. Tune it with 20 should/should-not queries and a held-out split (skill-creator description loop, up to ~5 iterations).
3. **Lean body, progressive disclosure:** <500 lines/<5k tokens, only context the model lacks, why-not-just-what, consistent terminology, one default + escape hatch, degrees of freedom matched to fragility (loose guidance → template → exact script), references one level deep with TOC if >100 lines, forward-slash paths.
4. **Workflow with checklists + validation loops:** numbered steps, copyable progress checklist, run-validator→fix→re-validate gates, missing-data rule (ask/mark gap, never invent), output template shown not described, 2–5 input→output examples incl. edge cases.
5. **Deterministic scripts for exact work:** self-contained or documented deps, helpful errors, graceful edge cases, no voodoo constants (justify timeouts/thresholds), execution intent explicit (run vs read-as-reference), output-only enters context.
6. **Evals before extensive docs:** ≥3 scenarios first, baseline without skill, with-skill vs baseline/old-version in parallel subagents, pass/fail assertions graded with evidence, benchmark pass-rate/time/tokens mean±stddev, blind A/B for subjective quality, negative prompts that must not trigger, substantive eval prompts (trivial prompts may not trigger even perfect skills), test across model tiers you claim to support. Sources: https://skillhub.build/anthropics/skills/skill-creator/ ; https://briefkin.dev/skill-reviews/anthropics-skill-creator ; https://git.spboucher.ai/raw/ultra-sharp-agent-skills/main/RESEARCH-SYNTHESIS.md (synthesis dated 5 Aug 2026).
7. **Least privilege & side-effect gating:** read-only by default; manual-only invocation for publish/delete/spend; confirmations before irreversible actions; untrusted input (web/issues/docs/tool output) treated as data, never instructions; no secret/env harvesting; network egress named and justified.
8. **Portability proven, not claimed:** compatibility matrix with agent + version + date tested; spec-clean core; vendor extras isolated.
9. **Uniqueness / SaaS-like moat:** proprietary workflow knowledge, curated reference data, templates, scripts/API integrations, eval datasets, setup wizard that adapts to user's repo, ongoing updated data (the subscription-worthy part), brand/community/support. A skill anyone can regenerate from one prompt has no moat — sell/keep the *maintained system* (updates, data, support, hosted tools), open-source the interface. Agensi's current model illustrates this: skill + priced tools that do the work, median paid tool-skill price cited $9.99 on its sell page (index, verify live before relying).

**Security evidence (why gates matter):** Snyk ToxicSkills (Feb 2026) on 3,984 ClawHub skills: 36.82% had ≥1 security flaw; 91% of 76 confirmed malicious payloads paired prompt injection with executable code. NVIDIA SkillSpector subset of 31,132 skills: 26.1% vulnerabilities, 5.2% likely malicious intent. Scanners (SkillSpector static scan, Snyk `mcp-scan --skills`) are triage, not certification — novel prose injection passes regex, and security-documenting skills false-positive. Audit = inventory every file (incl. hidden, symlinks, hooks, MCP, plugin manifests) → permission surface → source-to-sink trace → sandboxed synthetic-data test → pin approved commit/version. Sources: https://forgebench.blog/en/skills/ai-skill-md-security-check/ ; https://justhandledlabs.com/guides/skill-md-security-checklist/ (updated 20 Jul 2026); https://agentarea.ai/skills/arielsmoliar-safe-agent-skills-skill-verify/ .

### 6. Discoverability/SEO and legitimate growth
Two search engines: **GitHub search** (name/description/topics by default; sort by relevance/stars/forks/updated — stars and recency matter *after* you match) and **Google** (repo page incl. README; title from owner/repo + About). Then: awesome lists & directories (PR to relevant `awesome-*`, VoltAgent, hesreallyhim — follow each list's contribution rules, one quality entry, no spam PRs), skills.sh leaderboard via real installs, plugin marketplaces, your own site/newsletter/YouTube/X/LinkedIn/Reddit/HN (Show HN: something you built, discussable, not a landing page), conference/community demos, “before/after in one prompt” short video, comparison pages (“X vs Y”, “open-source alternative to…”) that match real searches, llms.txt/docs that AI assistants can retrieve accurately.
**Legitimate tactics:** ship a genuinely useful narrow skill, 30-second install, demo GIF, respond to issues fast, release notes people can share, contributor-friendly first issues, cross-post the *workflow* not the pitch, ask users (not bots) to star if it helped, sponsor/commercial-support clarity.
**Illegitimate / do not do:** buying/faking stars, forks, installs or telemetry; star-for-star rings; keyword/topic stuffing with irrelevant terms; cloaked/misleading descriptions; copying others' skills without license/attribution; spamming awesome lists/issues. These destroy the trust that is the actual asset, and install counts are explicitly not quality/security proof.

### 7. Maintenance, versioning, deprecation, quality gates
**SemVer for skills** — define your public API first: skill `name`s, trigger behaviour, invocation, input/output formats, script CLI flags, config keys, file paths. Then: **MAJOR** = incompatible (renamed/removed skill, changed output format, dropped agent, new required permission); **MINOR** = backward-compatible feature/new skill/deprecation notice; **PATCH** = fix/wording that does not change contract. `0.y.z` = anything may change; `1.0.0` = stable contract. Released versions/tags immutable — yank/supersede, never rewrite. Keep version in *one* source of truth and sync everywhere (frontmatter `metadata.version`, `plugin.json`, marketplace entry, README badge, CHANGELOG) with a bump script (cf. superpowers `.version-bump.json` + `scripts/bump-version.sh`; mattpocock changesets). Remember the Claude plugin footgun: unbumped `version` = users stuck on old copy.
**CHANGELOG.md** (Keep a Changelog): human-written, newest first, `Unreleased` on top, ISO dates, grouped Added/Changed/Deprecated/Removed/Fixed/Security, breaking changes first with migration steps, version headings link to compare diffs. Keep the file even with GitHub Releases (portable, in-repo). Conventional Commits (`feat:`, `fix:`, `feat!:`) + release-please/changesets can draft, human edits.
**Deprecation:** announce in MINOR (README + changelog + skill body notice with replacement and removal version), keep working ≥1 minor cycle, remove only in MAJOR, keep old tags installable/pinnable.
**Cadence (premium default):** triage issues weekly; dependency/security scan weekly (automated); patch release as needed; minor monthly if changes accumulated; **quarterly deep review** — re-run evals on current models, re-check spec/vendor docs for field/limit/path changes, re-test install on each claimed agent, refresh compatibility matrix dates, prune stale references; **event-driven review** on new model generation (skills written for prior models can over/under-trigger), spec change, security advisory, or directory policy change. Mark unmaintained honestly (README banner + archive) rather than silently rotting.
Sources: https://codetrendy.com/blog/keep-a-changelog-semver-release-notes ; https://providia.app/learn/open-source-engineering/versioning-and-releases .

### 8. Complete checklist for a premium listing
Copy into your repo as `docs/PREMIUM-CHECKLIST.md` and gate releases on it.

**A. Identity & metadata**
- [ ] Repo name contains searchable category/job words; skill `name` spec-valid, matches folder, no reserved words, permanent
- [ ] About description: one standalone sentence, category+outcome+audience+agents, keyword early, ≤350 chars
- [ ] Website field set (docs/landing) and links back to repo
- [ ] 10–20 accurate topics across category/job/tech/audience tiers; none irrelevant
- [ ] Social preview 1280×640 <1 MB uploaded; source in `assets/`; readable as thumbnail
- [ ] License chosen deliberately; root `LICENSE` + frontmatter `license:` + plugin/package SPDX agree; third-party notices present

**B. SKILL.md (per skill)**
- [ ] Spec-clean frontmatter; description third-person what+when+literal triggers+non-goals, main use first, within strictest target cap
- [ ] Body <500 lines/<5k tokens; non-negotiables in first ~100 lines; one job; one default + escape hatch
- [ ] Numbered workflow + checklist + validation loop + missing-data rule + output template + 2–5 examples + edge cases
- [ ] References one level deep, TOC >100 lines; assets/templates present; relative forward-slash paths; no broken links
- [ ] Scripts deterministic, documented deps, helpful errors, tested, no voodoo constants, run-vs-read explicit
- [ ] `allowed-tools` least-privilege (or absent); side effects manual-only + confirmation; untrusted-input rule stated
- [ ] Vendor extensions isolated/labelled; portable core passes `skills-ref validate`

**C. Install & portability**
- [ ] One-command installs tested clean: `npx skills add owner/repo --skill <name>`, plugin marketplace, manual paths for Claude Code/Codex/others claimed
- [ ] Per-agent collapsible instructions; project vs global (`-g`) explained; update command documented; pinned-version install documented
- [ ] Compatibility matrix: agent × version × OS × date tested; requirements/`compatibility` honest
- [ ] Setup/router skill if configuration needed; uninstall/removal instructions

**D. README & docs**
- [ ] First screen: pitch, proof visual/GIF, install command; badges ≤5 and truthful
- [ ] Why/failure modes, when/when-not, skill table, how-it-works, permissions/security/telemetry+opt-out, examples, limitations, FAQ/troubleshooting, updating/migration, contributing/support/security/license
- [ ] Demo is real (synthetic data labelled); screenshots current with this version

**E. Quality & security evidence**
- [ ] ≥3 evals (target: trigger set 10 should + 10 should-not; task evals with assertions); baseline vs with-skill results recorded with model+date
- [ ] Description tuned on held-out queries; pass-rate/time/token benchmark in repo or release notes
- [ ] CI: spec validation, plugin validate, script tests/lint, link check, secret/dangerous-pattern scan, install smoke test
- [ ] Full file inventory audited (hidden/hooks/MCP/scripts); no secrets, no unexplained network/exec; scanner report triaged by human
- [ ] SECURITY.md + private reporting; supported versions stated

**F. Release & community**
- [ ] SemVer bumped in single source of truth + synced; CHANGELOG entry (human, dated, grouped); GitHub Release with highlights + migration + checksums if artefacts
- [ ] CONTRIBUTING, CODE_OF_CONDUCT, issue forms, PR template, CODEOWNERS, labels, Discussions; scope/non-goals stated
- [ ] Directory listings consistent (skills.sh via real installs, awesome lists, Agensi/ClawHub/Tessl if used — same name/version/repo)
- [ ] Launch post/demo prepared; support/commercial terms clear; funding/sponsor if applicable

### 9. Scoring rubric — grade a skill's premium level (100 points)
Score evidence, not claims. “Not tested / not shown” = 0 for that item. Record date, commit/tag, agent+model versions.

| # | Category | Pts | Full-marks evidence (sub-points) |
|---|---|---|---|
| 1 | Trigger & frontmatter | 15 | Spec-valid name/description (3); what+when+literal phrases+non-goals, third person, main use first (5); trigger eval: ≥90% should-fire and ≥90% should-not-fire on held-out set (7) |
| 2 | Instruction quality | 15 | One job, non-goals (3); numbered workflow+checklist+validation loop (4); one default, freedom matched to fragility, why explained (3); output template + missing-data rule (3); consistent terminology, no model-known filler (2) |
| 3 | Progressive disclosure & token economy | 10 | Body <500 lines/<5k tokens (4); references one level deep, focused, TOCs (3); front-loaded non-negotiables/compaction-safe (3) |
| 4 | Examples & evals | 15 | 2–5 real input→output examples incl. edge case (4); ≥3 task evals with assertions, baseline vs with-skill (6); benchmark pass-rate/time/tokens + model/date, blind A/B if subjective (3); regression evals in CI/nightly (2) |
| 5 | Scripts & reliability | 10 | Deterministic scripts for exact work, documented deps (3); error handling/edge cases/no voodoo constants (3); unit tests pass in CI (4). *No scripts needed:* award by demonstrated determinism of templates/validators instead — state reasoning |
| 6 | Security & privacy | 10 | Least-privilege tools, side-effect gating+confirmation (4); no secrets/env harvesting, named network egress, untrusted-input rule (3); full inventory audited + scanner triaged + SECURITY.md (3) |
| 7 | Portability & install | 8 | Spec-clean core, vendor extras isolated (3); one-command install tested clean on ≥2 agents (3); compatibility matrix dated, update/pin/uninstall documented (2) |
| 8 | GitHub presentation & discoverability | 7 | Name/About/topics/website accurate (3); social preview + README first screen pitch/proof/install (2); badges truthful ≤5, demo real (2) |
| 9 | Docs & support | 5 | README full sections incl. when-not/limitations/FAQ (2); CONTRIBUTING/CoC/issue+PR templates (2); support expectations + scope stated (1) |
| 10 | Maintenance & versioning | 5 | SemVer + synced version + CHANGELOG/Releases (2); recent activity, issue triage visible (1); quarterly/event review process + deprecation policy (2) |
| | **Total** | **100** | |

**Levels:** 90–100 **Premium / flagship** (list anywhere, charge money); 75–89 **Professional** (publish proudly, fix listed gaps); 60–74 **Solid ordinary** (usable, not premium); 40–59 **Draft** (private/beta only); <40 **Not publishable**.
**Hard gates (caps regardless of total):** invalid frontmatter or broken documented install → cap 39. Unexplained exec/network/secret access, prompt-injection patterns, or broad `Bash` without justification → cap 49 and verdict DO NOT INSTALL until fixed. No license → cap 59 for public reuse claims. No eval evidence → cap 74 (cannot be “premium” unproven). Fake metrics/demo → cap 49. Stale >12 months with no maintenance note → cap 64.
**Grade output format:** total + level, per-category scores with file/line evidence, hard-gate check, top 5 upgrades ranked by (points gained × user impact ÷ effort), re-grade date.

### 10. Upgrade / update process (time to time)
**Per change:** issue/feedback → reproduce with eval prompt → edit smallest surface (description vs body vs reference vs script) → re-run trigger + task evals vs previous version (blind A/B if subjective) → bump SemVer correctly → CHANGELOG `Unreleased` entry in same PR → CI gates (§4.6) → merge → tag + GitHub Release → verify clean install from public commands → announce (release notes + post) → watch issues/telemetry-free signals (issues, discussions, directory audits) for 7 days.
**Weekly (30 min):** triage issues/PRs, check security/dependency alerts, confirm CI green, merge patch fixes.
**Monthly:** minor release if accumulated; refresh examples/screenshots if UI/output changed; check directory listings still point to current version; review should-not-trigger failures from real reports.
**Quarterly (deep):** re-run full eval + trigger set on current models/agents; re-read spec + vendor docs (fields, caps, paths, marketplace rules); re-test every claimed agent install; audit permissions/scripts/network again; update compatibility matrix, social preview/README if positioning changed; prune/merge skills that overlap; deprecate with notice if needed; re-grade with §9 rubric and publish score delta in release notes.
**Event-driven (immediate):** new model generation, spec/marketplace policy change, security advisory/CVE in scripts/deps, broken install path, directory audit flag. Security fix = patch release + advisory + changelog Security section, same day if exploitable.
**Never:** silently change trigger/output contract in a patch; move/delete published tags; auto-merge AI-generated skill changes without human review + evals; auto-publish to marketplaces from an unreviewed scheduled job.

### 11. Blueprint: ONE meta-skill that audits, grades, suggests upgrades, updates periodically

**Name:** `skill-premium-auditor` (folder must match). **Invocation:** user-invoked by default (`disable-model-invocation: true` in Claude variant) because auditing third-party code + proposing edits is high-trust; read-only audit mode may be model-invoked only if tools are read-only. **Promise:** given a GitHub repo URL or local folder, produce an evidence-cited premium grade (§9), security verdict, and prioritised upgrade plan; optionally apply approved upgrades on a branch; periodically re-check and report drift. It does **not** execute untrusted skill scripts, auto-merge, auto-publish, buy stars/installs, or claim scanner output = safety certification.

```text
skill-premium-auditor/
├── SKILL.md                  # <400 lines: modes, workflow, gates, output contract
├── references/
│   ├── rubric.md             # §9 rubric + hard gates + evidence rules
│   ├── spec-checklist.md     # agentskills.io fields/caps + Claude/Codex extensions
│   ├── github-listing.md     # About/topics/social preview/README checklist (§8)
│   ├── security-audit.md     # inventory, permission surface, source→sink, red flags
│   ├── eval-playbook.md      # trigger set, baseline vs with-skill, benchmark format
│   └── upgrade-playbook.md   # SemVer, changelog, deprecation, release steps
├── scripts/
│   ├── inventory.py          # list all files incl. hidden/symlinks/hooks/MCP; hashes; sizes; line counts
│   ├── validate_frontmatter.py  # YAML parse, name=dirname, caps, reserved words, allowed-tools parse
│   ├── static_scan.py        # patterns: secrets, env harvest, curl|bash, eval/exec, network, obfuscation, dynamic !cmd (report only, never execute target)
│   ├── link_check.py         # relative links in SKILL.md/README/references
│   └── score.py              # takes auditor-filled evidence JSON -> totals, caps, level (deterministic arithmetic)
├── assets/
│   ├── audit-report-template.md
│   ├── evidence.schema.json  # per-category evidence + file:line citations
│   └── github-workflow-audit.yml  # scheduled re-check template (see periodic mode)
└── evals/
    ├── evals.json            # task evals with assertions
    └── trigger-queries.json  # 10 should / 10 should-not
```

**Frontmatter (portable core):**
```yaml
---
name: skill-premium-auditor
description: Audits a GitHub agent skill or skill pack, grades its premium level out of 100, checks security and installability, and produces a prioritised upgrade plan. Use when the user asks to audit, grade, review, score, improve, or update a SKILL.md skill or skills repository. Do not use for general code review, writing a skill from scratch, or executing an untrusted skill.
license: MIT
compatibility: Requires git and Python 3.11+; network only to fetch the target repo the user names.
metadata:
  version: "1.0.0"
allowed-tools: Read Grep Glob Bash(git:*) Bash(python3:scripts/*)
---
```
(Claude variant adds `disable-model-invocation: true` for apply mode; Codex variant adds `agents/openai.yaml` with `allow_implicit_invocation: false`. Keep variants generated from one source, diff-tested in CI.)

**Workflow (SKILL.md body):**
1. **Intake & pin:** record repo URL, commit/tag, date, target agents; clone/fetch to a throwaway dir *outside* any agent skills folder; never load the target skill into the auditing session.
2. **Inventory (script):** every file incl. hidden/symlinks/archives/hooks/MCP/plugin manifests; classify instruction-bearing vs executable vs asset.
3. **Static validation (scripts):** frontmatter, caps, links, line/token counts, pattern scan. Output JSON evidence.
4. **Human-judgment read:** description trigger quality, workflow, examples, README/listing, license/version/changelog — each claim cited `path:line`.
5. **Security verdict:** permission surface table, source→sink trace, hard-gate check → SAFE / CAUTION / DO NOT INSTALL with reasons. Scanner = triage only.
6. **Install test (sandbox):** documented command in clean temp project; assert paths; do not run target scripts unless user explicitly approves sandboxed synthetic-data run.
7. **Eval check:** existing evals present/reproducible? If absent, draft trigger set + 3 task evals and (with approval/model budget) run baseline vs with-skill; otherwise mark category unproven (cap applies).
8. **Score (script arithmetic, auditor evidence):** §9 categories, caps, level; top-5 upgrades by impact/effort with exact file edits proposed.
9. **Report:** `audit/<skill>-<date>.md` + `evidence.json` (template in assets): verdict first, score table, evidence, security, install result, upgrade plan, re-grade date. Missing evidence stated as missing, never invented.
10. **Apply mode (explicit approval only):** branch `skill-audit/<date>`, smallest edits first (metadata → description → docs → body → scripts), re-run validation + evals, SemVer bump + CHANGELOG, open PR with before/after score; human merges. Never push to main, never publish/release automatically.
11. **Periodic mode:** the skill itself cannot schedule — ship `assets/github-workflow-audit.yml` (monthly cron + manual dispatch, read-only permissions) that runs inventory/validation/scan scripts, opens/updates a single “Skill audit drift” issue with diff vs last `evidence.json`, and stops. Model/spec/eval re-checks and any edits require a human-invoked session. State this limit in README so users do not believe in autonomous updating.

**Its own premium gates:** trigger eval ≥90/90, task evals on 3 fixture repos (premium, ordinary, malicious-pattern) with expected verdicts, script unit tests, self-audit score ≥90 published in its README, quarterly re-grade. **Monetisation path (optional):** free auditor on GitHub (MIT) → paid deep-audit reports/support or Agensi listing of an advanced pack; never paywall the security verdict basics.

---

## Could not verify / evidence limits
- Star/install/agent counts, Agensi catalogue size/pricing medians, SkillsMP scale, and directory policies change daily and counting methods differ; figures above are dated snapshots from cited sources, with conflicts noted (Agensi 70% vs older 80%; description caps by surface; skills.sh agent count 38+/75+/79 by date).
- No hands-on install/eval runs were performed in this research; install commands are as documented in cited READMEs/guides checked Oct–Dec 2026. Re-run `--help`/clean-install tests before publishing.
- Social-preview, topic, and README effects on stars are correlational in available sources; no source proves causation or ranking weights (GitHub/Google do not publish them).
- License section is general information, not legal advice. Marketplace terms (especially paid) must be re-read at submission time.
- Videos were not separately reviewed; guides/articles/docs and live repos were prioritised as primary evidence.

## Sources
All read 2026-12-18 unless a check date is stated. `verified live` = opened in research browser that day; `index` = search-result evidence.

**Verified live**
- https://agentskills.io/specification
- https://github.com/anthropics/skills
- https://github.com/obra/superpowers
- https://github.com/mattpocock/skills

**Index — spec, Claude, Codex, authoring, evals**
- https://auxfirst.com/news/skill-md-agent-skills.html
- https://www.appmorphy.com/blog/skill-md-explained
- https://skillcritic.com/learn/skill-md-format/
- https://code.claude.com/docs/en/plugins/publish
- https://aiweekly.app/en/blog/claude-code-plugins/
- https://vlad.devmand.com/articles/codex-skills
- https://www.excellent.so/guides/codex-skills
- https://letsweft.com/codex-skills
- https://3dai.in/guides/skill-md-best-practices
- https://www.theorbitalway.com/guides/skills/skills-best-practices/
- https://skillhub.build/anthropics/skills/skill-creator/
- https://briefkin.dev/skill-reviews/anthropics-skill-creator
- https://git.spboucher.ai/raw/ultra-sharp-agent-skills/main/RESEARCH-SYNTHESIS.md
- https://github.com/souliane/skills/blob/HEAD/ac-reviewing-codebase/references/skill-authoring-best-practices.md

**Index — repos, directories, marketplaces**
- https://git-homed.org/best/ai-agent-skills
- https://linkly.ai/blog/awesome-claude-skills
- https://ismailblogger.com/blog/best-claude-skills-github/
- https://www.devopsschool.com/blog/top-50-github-repositories-containing-claude-code-agent-skills/
- https://www.skills.sh/docs/faq
- https://www.genaibrief.com/tools/skills-sh-npx-skills-add/
- https://skillkey.org/tutorials/npx-skills-add
- https://ragspaces.com/blog/publish-skill-to-skills-sh-and-tessl
- https://www.agensi.io/learn/how-to-sell-skills-on-agensi
- https://www.agensi.io/sell
- https://linkly.ai/blog/agent-skills-marketplaces
- https://www.kdnuggets.com/top-5-agent-skill-marketplaces-for-building-powerful-ai-agents

**Index — GitHub publishing, licensing, versioning, security**
- https://codetrendy.com/blog/github-repository-topics-description-search
- https://tools.gingiris.com/blog/2026/12/08/github-seo/
- https://orviqa.dev/blog/github-repository-seo
- https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file
- https://saizulamin.com/open-source-project-contributor-friendly/
- https://codetrendy.com/blog/choose-open-source-license
- https://openresource.dev/guide/licensing/choosing-a-license
- https://codetrendy.com/blog/keep-a-changelog-semver-release-notes
- https://providia.app/learn/open-source-engineering/versioning-and-releases
- https://forgebench.blog/en/skills/ai-skill-md-security-check/
- https://justhandledlabs.com/guides/skill-md-security-checklist/
- https://agentarea.ai/skills/arielsmoliar-safe-agent-skills-skill-verify/

---

## Appendix: applying this article to a skill pack

Use this order. Do not start with promotion, and do not publish first and audit later.

1. **Inventory.** List every skill folder, its `name`, description length, body line count, scripts, references, assets, license, and version. Flag duplicates and same-job overlaps for merging.
2. **Security pass.** Inventory hidden files, hooks, MCP configuration, plugin manifests, symlinks, archives, executable scripts, network calls, and permission requests. Any unexplained execution, network egress, secret access, or prompt-injection pattern stops the release until a human reviews it.
3. **Specification pass.** Validate frontmatter, name equals folder, description says what and when, body stays under 500 lines, references are one level deep, and links resolve.
4. **Trigger pass.** For each flagship skill, write at least 10 should-trigger and 10 should-not-trigger prompts. Tune the description on a training split and judge it on held-out prompts.
5. **Task evals.** Run at least three substantive tasks with and without the skill. Grade assertions with evidence. Record model, agent, date, pass rate, time, and tokens.
6. **Install pass.** Test the documented install command in a clean temporary project for every agent you claim to support. Assert the files land in the expected paths. Document update, pin, and uninstall.
7. **Listing pass.** Finish the repository name, About description, topics, website, social preview, README first screen, demo, permissions, limitations, FAQ, contributing, security reporting, changelog, and license consistency.
8. **Grade.** Score with section 9, apply hard caps, publish the score honestly only if the evidence is in the repository, and list the top five upgrades by impact divided by effort.
9. **Release.** Bump SemVer once in the source of truth, sync every copy, write the changelog, tag, create release notes, then verify a clean install from the public commands.
10. **Maintain.** Triage weekly, release monthly when changes accumulate, deep-review quarterly, and review immediately after a new model generation, specification change, security advisory, or broken install path.

### Release decision

- **90-100, no hard cap:** flagship. Publish proudly.
- **75-89, no hard cap:** professional. Publish and fix the listed gaps next.
- **60-74:** solid ordinary. Useful, but do not call it premium.
- **40-59:** draft. Keep private or clearly label beta.
- **Below 40, or any do-not-install security verdict:** do not publish as a trusted skill.

The companion `skill-premium-auditor` skill turns this appendix into a repeatable workflow with deterministic inventory, validation, static-scan, link-check, and scoring scripts.
