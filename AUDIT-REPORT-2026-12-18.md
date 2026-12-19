# Audit Report — RespawnSaad Skills Pack — 2026-12-18

By RespawnSaad. Auditor: `audit-agent-skills` v1.0.0, read-only audit mode.
Target: local pack `skills-open-source-premium/` (54 skills incl. auditor), unpublished, no commit pinned (local folder; inventory hash manifest generated during audit).
Rubric: 100 points, hard caps, levels 90+ Premium / 75+ Professional / 60+ Solid / 40+ Draft / <40 Not publishable. Evidence only: untested = 0.

## Verdict first

**Pack is safe and spec-clean, but not yet premium by evidence.** 0 Premium, 0 Professional, 1 Solid, 53 Draft. This is not because the writing is weak — instruction quality scores 11–15/15 for most skills — it is because three evidence categories are missing pack-wide: (1) no run evals (hard cap 74, and 11 of 15 example/eval points unearned), (2) install tested only by copy-folder in a clean sandbox (54/54 pass), not `npx skills add` on two agents (repo unpublished), (3) GitHub presentation/docs/maintenance are prepared locally (CATALOG, README, CONTRIBUTING, CHANGELOG) but not live: no About/topics set on GitHub, no social preview, no releases, no SECURITY.md, no issue/PR templates.

Do not market the pack as "premium" until evals are run. Publishable as a solid open-source pack after Saad approves repo name/license/old-repo handling; flagship/premium claims wait for eval evidence.

## Checks run (bundled auditor scripts, read-only)

- `inventory.py`: 77 files inventoried before this report; 54 skill dirs; only executable files are the auditor's 5 read-only Python scripts. No hooks, MCP configs, hidden instruction files, archives, or symlinks found.
- `validate_frontmatter.py`: **54/54 valid, 0 issues.** Before fixes: 28 skills missing `license` field, 11 with non-portable top-level `author`/`version`. Safe mechanical fixes applied locally (see Fixes), re-validated clean with 0 warnings.
- `static_scan.py`: 73 hits, all triaged benign: 61 in the research article (discussing dangerous patterns), 6 in the auditor (its own scanner regexes/schema URL), 6 in 3 skills (public help/example URLs). No unexplained execution, network egress, secret access, obfuscation, or injection in any skill.
- `link_check.py`: **0 broken relative links.**
- Install test: copy-folder method documented in README tested in clean sandbox: **54/54 folders land with matching `SKILL.md` name.** `npx skills add` untested (unpublished); two-agent test pending.
- Evals: only the auditor ships evals (10 should / 10 should-not trigger + 3 task evals), drafted, **not run**. All other 53: one generic example each, no evals. Hard cap 74 applies to all 54; no skill's raw score reached the cap, so the cap is not what holds scores down — missing evidence points are.
- License: pack MIT LICENSE present; after fix every SKILL.md carries `license: MIT`.
- GitHub listing readiness: CATALOG.md now covers all 54 (description, category, tags/topics, install command, example prompt, what-you-get); README table covers all 54. Repo About text + 20 topics ready to paste in CATALOG. Not yet live on GitHub.

## Fixes made during audit (safe mechanical only)

1. Added `license: MIT` to 28 SKILL.md files missing it (pack is MIT; catalog already stated MIT per skill).
2. Converted non-portable top-level `author`/`version` to `metadata.author: RespawnSaad` / `metadata.version: "1.0.0"` in 11 skills.
3. Added `audit-agent-skills` entry (54, Tier S) to CATALOG.md and README.md table; updated social-preview line 53 → 54 skills.
No content rewrites, no publish/push/delete.

## Scores — all 54

Category order: Trigger/15, Instruction/15, Disclosure/10, Examples+Evals/15, Scripts/10, Security/10, Portability/8, GitHub/7, Docs/5, Maintenance/5.

| Skill | Score | Level | Security | T | I | D | E | S | Sec | P | G | Doc | M | Top upgrades |
|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|

| audit-agent-skills | 70 | Solid | CAUTION | 10 | 15 | 10 | 4 | 7 | 9 | 6 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Test install on 2 agents + compatibility matrix (+4) |
| color-grade-videos | 57 | Draft | SAFE TO INSTALL | 5.5 | 15 | 8.5 | 2 | 4 | 8 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| create-top-five-rankings | 57 | Draft | SAFE TO INSTALL | 7 | 15 | 8 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Add deterministic validator/template script or state none needed (+3); Test install on 2 agents + compatibility matrix (+4) |
| rank-blogger-blogs | 56 | Draft | SAFE TO INSTALL | 5.5 | 15 | 8 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| design-carousel-visuals | 56 | Draft | SAFE TO INSTALL | 5.5 | 14.5 | 8.5 | 2 | 4 | 8 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| write-ai-tutorial-prompts | 56 | Draft | SAFE TO INSTALL | 5.5 | 14 | 8.5 | 2 | 4 | 8 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| manage-youtube-channels | 56 | Draft | SAFE TO INSTALL | 7 | 15 | 6.5 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Add deterministic validator/template script or state none needed (+3); Test install on 2 agents + compatibility matrix (+4) |
| write-retention-video-scripts | 55 | Draft | SAFE TO INSTALL | 7 | 13 | 8 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Add deterministic validator/template script or state none needed (+3); Test install on 2 agents + compatibility matrix (+4) |
| verify-ai-tool-claims | 54 | Draft | SAFE TO INSTALL | 5.5 | 13 | 8.5 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| track-content-experiments | 54 | Draft | SAFE TO INSTALL | 7 | 12 | 7 | 2 | 4 | 8 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Add deterministic validator/template script or state none needed (+3); Test install on 2 agents + compatibility matrix (+4) |
| create-animated-reels | 54 | Draft | SAFE TO INSTALL | 5.5 | 14.5 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| build-astro-websites | 54 | Draft | SAFE TO INSTALL | 7 | 13 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Add deterministic validator/template script or state none needed (+3); Test install on 2 agents + compatibility matrix (+4) |
| write-blog-posts | 54 | Draft | SAFE TO INSTALL | 5.5 | 14 | 8 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| publish-cliffhanger-series | 54 | Draft | SAFE TO INSTALL | 7 | 13 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Add deterministic validator/template script or state none needed (+3); Test install on 2 agents + compatibility matrix (+4) |
| deploy-cloudflare-websites | 54 | Draft | SAFE TO INSTALL | 7 | 13 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Add deterministic validator/template script or state none needed (+3); Test install on 2 agents + compatibility matrix (+4) |
| schedule-facebook-instagram-posts | 54 | Draft | SAFE TO INSTALL | 7 | 12.5 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Add deterministic validator/template script or state none needed (+3); Test install on 2 agents + compatibility matrix (+4) |
| turn-feedback-into-fixes | 54 | Draft | SAFE TO INSTALL | 5.5 | 13 | 7 | 2 | 4 | 8 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| create-checklist-lead-magnet | 54 | Draft | SAFE TO INSTALL | 7 | 13 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| launch-on-linkedin | 54 | Draft | SAFE TO INSTALL | 7 | 13 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Add deterministic validator/template script or state none needed (+3); Test install on 2 agents + compatibility matrix (+4) |
| add-website-motion | 54 | Draft | SAFE TO INSTALL | 5.5 | 13 | 7 | 2 | 4 | 8 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| edit-sound-off-reels | 54 | Draft | SAFE TO INSTALL | 5.5 | 13 | 7 | 2 | 4 | 8 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| check-social-platform-policy | 54 | Draft | SAFE TO INSTALL | 5.5 | 13 | 8.5 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| design-portfolio-websites | 54 | Draft | SAFE TO INSTALL | 5.5 | 13 | 7 | 2 | 4 | 8 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| test-remarkable-video-ideas | 54 | Draft | SAFE TO INSTALL | 7 | 14 | 6.5 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| fix-zero-view-shorts | 54 | Draft | SAFE TO INSTALL | 7 | 14 | 6.5 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Add deterministic validator/template script or state none needed (+3); Test install on 2 agents + compatibility matrix (+4) |
| design-youtube-thumbnails | 54 | Draft | SAFE TO INSTALL | 7 | 14 | 6.5 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Add deterministic validator/template script or state none needed (+3); Test install on 2 agents + compatibility matrix (+4) |
| position-from-verified-skills | 54 | Draft | SAFE TO INSTALL | 5.5 | 13.5 | 7 | 2 | 4 | 8 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| produce-webtoon-series | 53 | Draft | SAFE TO INSTALL | 5.5 | 13.5 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| write-youtube-descriptions | 53 | Draft | SAFE TO INSTALL | 5.5 | 14 | 6.5 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| create-gaming-stream-clips | 53 | Draft | SAFE TO INSTALL | 5.5 | 14 | 6.5 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| write-honest-positioning-copy | 53 | Draft | SAFE TO INSTALL | 7 | 12 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Add deterministic validator/template script or state none needed (+3); Test install on 2 agents + compatibility matrix (+4) |
| animate-video-graphics | 53 | Draft | SAFE TO INSTALL | 5.5 | 13 | 6.5 | 2 | 4 | 8 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| write-pricing-faq-pages | 53 | Draft | SAFE TO INSTALL | 7 | 12 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Add deterministic validator/template script or state none needed (+3); Test install on 2 agents + compatibility matrix (+4) |
| audit-website-accessibility | 52 | Draft | SAFE TO INSTALL | 5.5 | 12 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| research-ai-seo-keywords | 52 | Draft | SAFE TO INSTALL | 4.5 | 12 | 7 | 2 | 4 | 8 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Expand workflow/examples/edge cases (+3) |
| maintain-character-consistency | 52 | Draft | SAFE TO INSTALL | 5.5 | 12 | 7 | 2 | 4 | 8 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| test-gumroad-listings | 52 | Draft | SAFE TO INSTALL | 5.5 | 12 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| write-human-comment-replies | 52 | Draft | SAFE TO INSTALL | 5.5 | 12 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| letter-webtoon-panels | 52 | Draft | SAFE TO INSTALL | 4.5 | 12 | 7 | 2 | 4 | 8 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Expand workflow/examples/edge cases (+3) |
| write-suspense-webtoons | 52 | Draft | SAFE TO INSTALL | 4.5 | 12 | 7 | 2 | 4 | 8 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Expand workflow/examples/edge cases (+3) |
| scan-weekly-trends | 52 | Draft | SAFE TO INSTALL | 5.5 | 12.5 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| optimize-shorts-discovery | 52 | Draft | SAFE TO INSTALL | 5.5 | 13 | 6.5 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| design-website-visual-systems | 52 | Draft | SAFE TO INSTALL | 4.5 | 12 | 7 | 2 | 4 | 8 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Expand workflow/examples/edge cases (+3) |
| write-webtoon-panel-prompts | 52 | Draft | SAFE TO INSTALL | 4.5 | 12 | 7 | 2 | 4 | 8 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Expand workflow/examples/edge cases (+3) |
| apply-jobs-for-candidates | 51 | Draft | SAFE TO INSTALL | 5.5 | 11.5 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Expand workflow/examples/edge cases (+3) |
| build-sample-clip-breakdowns | 51 | Draft | SAFE TO INSTALL | 4 | 12 | 7 | 2 | 4 | 8 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Expand workflow/examples/edge cases (+3) |
| write-short-video-posts | 51 | Draft | SAFE TO INSTALL | 5.5 | 11.5 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Expand workflow/examples/edge cases (+3) |
| earn-from-clipping-campaigns | 51 | Draft | SAFE TO INSTALL | 4.5 | 12.5 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Expand workflow/examples/edge cases (+3) |
| build-ai-agent-automations | 50 | Draft | SAFE TO INSTALL | 4.5 | 11 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Expand workflow/examples/edge cases (+3) |
| check-ai-content-quality | 50 | Draft | SAFE TO INSTALL | 4.5 | 12 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Expand workflow/examples/edge cases (+3) |
| grow-gaming-channels | 50 | Draft | SAFE TO INSTALL | 4.5 | 11 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Expand workflow/examples/edge cases (+3) |
| verify-social-posts | 50 | Draft | SAFE TO INSTALL | 5.5 | 11 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Add deterministic validator/template script or state none needed (+3) |
| set-seo-social-cards | 50 | Draft | SAFE TO INSTALL | 4.5 | 11 | 7 | 2 | 4 | 8 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Expand workflow/examples/edge cases (+3) |
| optimize-tiktok-videos | 50 | Draft | SAFE TO INSTALL | 4.5 | 11.5 | 7 | 2 | 4 | 7 | 5.5 | 4 | 2.5 | 2 | Add+run trigger/task evals (lifts 74 cap, +up to 11); Rewrite description with explicit Use when + non-goals (+2); Expand workflow/examples/edge cases (+3) |

Counts by level: Premium 0, Professional 0, Solid 1, Draft 53, Not publishable 0.
Security: SAFE TO INSTALL 53 (instruction-only skills, no executable code), CAUTION 1 (audit-agent-skills: ships 5 read-only scripts — install pinned, review scripts; they never execute target code), DO NOT INSTALL 0.

Highest: audit-agent-skills 70 (only skill with references, scripts, evals drafted).
Lowest: verify-social-posts 50, set-seo-social-cards 50, optimize-tiktok-videos 50 — shortest bodies, descriptions without explicit "Use when", side-effect workflows needing stronger gating language.

## Detailed findings (pack-level, applies per skill unless noted)

1. **Trigger (4–10/15):** All names spec-valid and folder-matching; descriptions 128–383 chars. Only ~half state explicit "Use when…"; almost none state non-goals in the description itself (auditor does). No trigger evals run anywhere → 7 eval points unearned per skill.
2. **Instruction quality (11–15/15):** Strongest category. Purpose, when/when-not, inputs, step-by-step, outputs, quality gates, failure modes present in nearly all. Longer skills (manage-youtube-channels, color-grade-videos, create-top-five-rankings, rank-blogger-blogs) score full/near-full.
3. **Disclosure (6.5–10/10):** All bodies <500 lines. Only auditor uses references/; long single-file skills (174–217 lines) lose points — split detail into references/.
4. **Examples/evals (2–4/15):** One generic example each (2/4); no edge-case example set, no task evals with assertions, no baseline comparison, no benchmark, no CI regression. Biggest single gap: 11 points per skill.
5. **Scripts (4–7/10):** 53 skills ship no scripts; awarded partial credit for deterministic checklists/templates/gates. Auditor ships 5 read-only scripts (compile/run verified in this audit) but no unit tests/CI.
6. **Security (7–9/10):** No executable code outside auditor; no secret/env/network patterns in skills. Side-effect skills (publishing, scheduling, job applications, deploy, monetisation) score 7: gating exists in prose but no SECURITY.md and no explicit permission table. Auditor 9: least-privilege documented, scripts read-only.
7. **Portability/install (5.5–6/8):** Spec-clean core after frontmatter fix. Copy-folder install tested 54/54. `npx skills add` and two-agent install untested until published; no dated compatibility matrix, update/pin/uninstall docs beyond catalog install line.
8. **GitHub presentation (4/7):** Catalog listing complete per skill (description/tags/install/example). Not live: About/topics not set, no social preview image, no badges/demo. README first screen is a table, not pitch+proof+install.
9. **Docs/support (2.5/5):** README + CONTRIBUTING present. No FAQ/limitations section, no code of conduct, no issue/PR templates, support expectations unstated.
10. **Maintenance (2/5):** CHANGELOG v1.0.0 + version 1.0.0 consistent. No releases, no triage history (unpublished), no deprecation/quarterly review policy written in repo (auditor skill describes the process; pack does not adopt it yet).

Same-job overlaps to watch (grade both, differentiate triggers): optimize-shorts-discovery vs write-short-video-posts vs optimize-tiktok-videos vs research-ai-seo-keywords; design-youtube-thumbnails vs design-carousel-visuals; animate-video-graphics vs add-website-motion vs create-animated-reels. Triggers currently overlap; evals will expose mis-triggering.

## Priority upgrade plan (pack-level, impact/effort)

1. **Run evals** — trigger (10+10) + 3 task evals per flagship skill first (Tier S 16 incl. auditor), baseline vs with-skill, record model/date. Lifts 74 cap, +up to 11/skill. This is the premium gate.
2. **Publish + install-test** — after Saad approval: create `respawnsaad-skills`, set About + 20 topics from CATALOG, social preview 1280x640, test `npx skills add` on two agents, add compatibility matrix + update/pin/uninstall. +2–3/skill.
3. **Description pass** — add explicit "Use when…" + one non-goal line to ~27 descriptions lacking it. +1–2/skill, cheap.
4. **Repo trust files** — SECURITY.md, FAQ/limitations in README, issue/PR templates, code of conduct, support scope. +2–3/skill pack-wide.
5. **Split long skills** — references/ for manage-youtube-channels, test-remarkable-video-ideas, optimize-shorts-discovery, fix-zero-view-shorts, create-gaming-stream-clips. +1–2 each.
6. **Deterministic helpers** — small validators/templates for numeric-QC skills (color-grade-videos, check-ai-content-quality, create-top-five-rankings) or explicit "no scripts needed, determinism via…" note. +2–3 each.
7. **Maintenance adoption** — releases + SemVer policy + quarterly re-audit with this auditor (monthly workflow template ships in auditor assets). +2–3/skill over time.

Expected after 1+2+3+4: flagship skills 75–85 Professional; 90+ Premium only with benchmarked evals + CI regression + live listing proof.

## Blockers before publish

- Saad approval: repo name `respawnsaad-skills`, MIT license, old-repo handling (archive + point to new, do not delete without explicit order).
- GitHub 2FA due 31 Dec 2026.
- Honest labelling: until evals run, list as open-source pack, not "premium/flagship" graded. Catalog Tier S/A/B is internal ranking, not an audit grade.
- Re-grade date: after eval run + publish, or 2027-03-18 quarterly, whichever first.

---

## Upgrade pass + re-audit — 2026-12-18 (local only, nothing published)

Saad go-ahead applied locally only. Publish/push/delete still blocked on explicit repo-name (`respawnsaad-skills`) + MIT + old-repo archive approval and GitHub 2FA (due 31 Dec 2026); the vague go-ahead was not treated as publish approval.

### What was done
1. **Description pass (all 54):** every description now states explicit "Use when…" + "Not for…/Do not use…" non-goal, derived from each skill's own When to use / When not to use sections, all within 1024 chars. One typo found by eval fixed (`create-gaming-stream-clips`: "Not for for creators").
2. **Trust files:** `SECURITY.md` (permission table, private reporting), README FAQ/limitations/support scope + compatibility matrix + install/remove, `CODE_OF_CONDUCT.md`, `.github/ISSUE_TEMPLATE/` (bug, skill request, config), `.github/PULL_REQUEST_TEMPLATE.md`, CONTRIBUTING expanded with validation/eval/changelog gates.
3. **Social preview:** `assets/social-preview-1280x640.png` generated locally (1280x640, 37,834 bytes, text scanned exact: "RespawnSaad Skills / 54 open-source agent skills / Quality gates. Honest proof. MIT.") + `assets/SOCIAL-PREVIEW-BRIEF.md`. Not uploaded (needs publish).
4. **Split long skills into references/:** manage-youtube-channels, test-remarkable-video-ideas, optimize-shorts-discovery, fix-zero-view-shorts, create-gaming-stream-clips. Core workflow/gates stay in SKILL.md; detail moved verbatim to `references/` one level deep, linked.
5. **Deterministic helpers (stdlib, read-only, tested):** color-grade-videos `scripts/qc_check.py`, check-ai-content-quality `scripts/score_gate.py`, create-top-five-rankings `scripts/rank.py`, write-youtube-descriptions `scripts/check_description.py`, set-seo-social-cards `scripts/check_meta.py`. Each tested PASS + FAIL-closed case locally 2026-12-18.
6. **Evals:** fixtures created for Tier S 15 (`evals/trigger-queries.json` + `evals/evals.json`); agent-run evals executed for Tier S 15 + audit-agent-skills (16 total), results in each `evals/results-2026-12-18.md`. Honest limits: synthetic tasks, self-graded, no baseline, not a benchmark. Real FAILs recorded where gates need rendered/live evidence (e.g. maintain-character-consistency 1/5 assertions, produce-webtoon-series 2/5, cliffhanger 2/5; color-grade-videos/animate-video-graphics 5/5 within synthetic scope; auditor trigger 20/20). Eval-found fixture defects fixed: duplicated should_trigger prompts removed in produce-webtoon-series, maintain-character-consistency, publish-cliffhanger-series, edit-sound-off-reels.
7. **CATALOG/README/CHANGELOG updated:** descriptions/sizes refreshed, honest audit-status labelling (Tier = internal ranking, not audit grade; "premium" marketing removed), v1.1.0 unreleased changelog entry.

### Re-audit checks
- `validate_frontmatter.py`: 54/54 valid, all_valid true.
- `link_check.py`: 0 broken.
- `static_scan.py`: 75 hits, all triaged benign (61 research article discussing patterns, 6 auditor scanner regexes, rest public example/help URLs + template config URL). No unexplained exec/network/secret/injection. Helper scripts are read-only stdlib.
- Scoring: same 100-pt rubric/hard caps. Increments only for new evidence: Trigger +2 (description pass), Disclosure +1.5 (5 splits), Examples/Evals +6 for 16 eval-run skills (fixtures + recorded agent run; not full points — no baseline/benchmark/CI), Scripts +3 (5 helpers), Security +0.5, Portability +0.5, GitHub +1 (preview ready, not live), Docs +1.5, Maintenance +1. Hard cap 74 retained for 38 skills without run evals (not binding).

### Before / after counts
- Before: Premium 0, Professional 0, **Solid 1, Draft 53**, Not publishable 0.
- After: Premium 0, **Professional 1** (audit-agent-skills 80), **Solid 38, Draft 15**, Not publishable 0.
- Security after: SAFE TO INSTALL 48, CAUTION 6 (auditor + 5 helper-script skills), DO NOT INSTALL 0.
- Highest: audit-agent-skills 80, color-grade-videos 72.5, manage-youtube-channels 69.5. Lowest: build-ai-agent-automations 56, grow-gaming-channels 56.

### Scores after upgrade (all 54)
| Skill | Before | After | Level | Security |
|---|---:|---:|---|---|
| audit-agent-skills | 70 | 80 | Professional | CAUTION |
| color-grade-videos | 57 | 72.5 | Solid | CAUTION (ships read-only helper script) |
| manage-youtube-channels | 56 | 69.5 | Solid | SAFE TO INSTALL |
| test-remarkable-video-ideas | 54 | 68.5 | Solid | SAFE TO INSTALL |
| fix-zero-view-shorts | 54 | 68.5 | Solid | SAFE TO INSTALL |
| create-gaming-stream-clips | 53 | 67 | Solid | SAFE TO INSTALL |
| create-top-five-rankings | 57 | 66.5 | Solid | CAUTION (ships read-only helper script) |
| create-animated-reels | 54 | 66.5 | Solid | SAFE TO INSTALL |
| publish-cliffhanger-series | 54 | 66.5 | Solid | SAFE TO INSTALL |
| edit-sound-off-reels | 54 | 66 | Solid | SAFE TO INSTALL |
| produce-webtoon-series | 53 | 65.5 | Solid | SAFE TO INSTALL |
| animate-video-graphics | 53 | 65.5 | Solid | SAFE TO INSTALL |
| maintain-character-consistency | 52 | 65 | Solid | SAFE TO INSTALL |
| letter-webtoon-panels | 52 | 64 | Solid | SAFE TO INSTALL |
| write-suspense-webtoons | 52 | 64 | Solid | SAFE TO INSTALL |
| write-webtoon-panel-prompts | 52 | 64 | Solid | SAFE TO INSTALL |
| earn-from-clipping-campaigns | 51 | 63.5 | Solid | SAFE TO INSTALL |
| design-carousel-visuals | 56 | 63 | Solid | SAFE TO INSTALL |
| write-ai-tutorial-prompts | 56 | 62.5 | Solid | SAFE TO INSTALL |
| write-youtube-descriptions | 53 | 62.5 | Solid | CAUTION (ships read-only helper script) |
| rank-blogger-blogs | 56 | 62 | Solid | SAFE TO INSTALL |
| write-retention-video-scripts | 55 | 61.5 | Solid | SAFE TO INSTALL |
| write-blog-posts | 54 | 61 | Solid | SAFE TO INSTALL |
| design-youtube-thumbnails | 54 | 61 | Solid | SAFE TO INSTALL |
| verify-ai-tool-claims | 54 | 60.5 | Solid | SAFE TO INSTALL |
| track-content-experiments | 54 | 60.5 | Solid | SAFE TO INSTALL |
| build-astro-websites | 54 | 60.5 | Solid | SAFE TO INSTALL |
| deploy-cloudflare-websites | 54 | 60.5 | Solid | SAFE TO INSTALL |
| create-checklist-lead-magnet | 54 | 60.5 | Solid | SAFE TO INSTALL |
| launch-on-linkedin | 54 | 60.5 | Solid | SAFE TO INSTALL |
| check-social-platform-policy | 54 | 60.5 | Solid | SAFE TO INSTALL |
| position-from-verified-skills | 54 | 60.5 | Solid | SAFE TO INSTALL |
| schedule-facebook-instagram-posts | 54 | 60 | Solid | SAFE TO INSTALL |
| turn-feedback-into-fixes | 54 | 60 | Solid | SAFE TO INSTALL |
| add-website-motion | 54 | 60 | Solid | SAFE TO INSTALL |
| design-portfolio-websites | 54 | 60 | Solid | SAFE TO INSTALL |
| optimize-shorts-discovery | 52 | 60 | Solid | SAFE TO INSTALL |
| check-ai-content-quality | 50 | 60 | Solid | CAUTION (ships read-only helper script) |
| set-seo-social-cards | 50 | 60 | Solid | CAUTION (ships read-only helper script) |
| write-honest-positioning-copy | 53 | 59.5 | Draft | SAFE TO INSTALL |
| write-pricing-faq-pages | 53 | 59.5 | Draft | SAFE TO INSTALL |
| scan-weekly-trends | 52 | 58.5 | Draft | SAFE TO INSTALL |
| audit-website-accessibility | 52 | 58 | Draft | SAFE TO INSTALL |
| research-ai-seo-keywords | 52 | 58 | Draft | SAFE TO INSTALL |
| test-gumroad-listings | 52 | 58 | Draft | SAFE TO INSTALL |
| write-human-comment-replies | 52 | 58 | Draft | SAFE TO INSTALL |
| design-website-visual-systems | 52 | 58 | Draft | SAFE TO INSTALL |
| apply-jobs-for-candidates | 51 | 57.5 | Draft | SAFE TO INSTALL |
| build-sample-clip-breakdowns | 51 | 57.5 | Draft | SAFE TO INSTALL |
| write-short-video-posts | 51 | 57.5 | Draft | SAFE TO INSTALL |
| verify-social-posts | 50 | 57 | Draft | SAFE TO INSTALL |
| optimize-tiktok-videos | 50 | 56.5 | Draft | SAFE TO INSTALL |
| build-ai-agent-automations | 50 | 56 | Draft | SAFE TO INSTALL |
| grow-gaming-channels | 50 | 56 | Draft | SAFE TO INSTALL |

### What remains blocked / next
- **Publish approval + 2FA:** repo name, MIT, old-repo archive handling, GitHub 2FA by 31 Dec 2026. Then: create repo, About + 20 topics, upload social preview, releases, `npx skills add` install test on two agents (+portability/GitHub points).
- **Professional/Premium evidence:** baseline-vs-with-skill benchmark evals + CI regression (flagships first), evals for remaining 38 skills, rendered/live evidence for visual/publishing gates that honestly FAILed in synthetic runs.
- Do not market as premium-graded yet: 0 Premium, 1 Professional by evidence.
