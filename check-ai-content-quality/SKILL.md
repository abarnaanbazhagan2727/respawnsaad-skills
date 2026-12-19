---
name: check-ai-content-quality
description: "Fail-closed quality assurance for AI-assisted content: a 92/100 scored gate, automatic critical failures, rights and safety checks, and independent verification before publishing. Use when final check on any AI-assisted post, tutorial, video script, or listing before approval/publishing. Not for rubber-stamping your own draft without independently re-opening sources."
license: MIT
---

# AI Content QA, Rights and Safety

By RespawnSaad

## Purpose
Fail closed: no post ships unless it passes a 92/100 quality gate and every critical gate. Revise, re-check, or reject — never lower the bar to meet a calendar.

## When to use
- Final check on any AI-assisted post, tutorial, video script, or listing before approval/publishing.
- Any claim, link, price, prompt, or visual changed after the first pass.
- Auditing a backlog for fabricated claims, broken links, or rights problems.

## When not to use
- Rubber-stamping your own draft without independently re-opening sources.
- Representing a draft as tested, a recommendation as installed, or a scheduled post as published.
- Shipping below the bar because a slot is empty.

## Inputs
- The draft plus claim ledger (claim, source URL, date, confidence), prompt/workflow text, visuals, links, and platform targets.
- Rights notes for images, clips, music, voice/likeness, and stock/AI assets.
- Platform character/hashtag limits for each version, checked current.

## Step-by-step
1. **Independent verification.** The checker re-opens sources and links itself; it does not trust the drafter's notes. Hands-on vs desk-researched is labelled truthfully, with a `last checked` date.
2. **Score the gates (100 points).** Accuracy/evidence 20, practical usefulness 15, prompt/workflow completeness 15, tool research/links 10, hook/storytelling 10, originality 10, visual/audio 10, platform-native structure 5, SEO/accessibility 5. Record per-gate points. Deduct for unverified wording, thin usefulness, incomplete prompts, untested claims presented as tested, weak hooks, derivative structure, visual defects, identical cross-platform copy, and missing alt text.
3. **Critical failures override the score.** Any one means revise or reject regardless of total: (a) unverified claim, fabricated feature/ranking/test, misleading `best`; (b) broken/unsafe/unofficial link or unverified price/free-tier promise; (c) missing exact prompt/steps where a workflow is promised; (d) copied work or unclear rights; (e) misleading income/viral guarantee or wrong policy claim; (f) missing required AI/platform disclosure; (g) unreadable mobile text, deceptive thumbnail, fake product UI, major defect; (h) identical mass-produced copy across platforms.
4. **Claim ledger check.** Every factual claim has source, date, confidence. No unverified figure stated as fact; estimates labelled as estimates with their source.
5. **Link and price check.** Every tool link opened and lands on the official destination; every price/free tier re-verified or removed.
6. **Completeness check.** Where a workflow is taught, the full prompt/steps are present and copyable. Specificity floor: at least one number, one named entity, and one concrete detail per ~100 words.
7. **Hook and structure.** Hook names subject, stakes, and speed with clarity; one call to action per platform version; copy adapted natively per platform within its character and hashtag limits — never one text pasted everywhere.
8. **Visual gate.** Full text scan of every image word-by-word against the brief; readable at phone size; no fake UI, logos, or statistics; alt text written; captions/subtitles accurate.
9. **Rights and safety.** Copyright, commercial-use terms, voice/likeness rights, stock licences, and AI-asset restrictions checked before recommending production or monetisation. No passwords, private client info, or confidential data in prompts, visuals, or docs. Primary sources first.
10. **Verdict.** Ship only at ≥92/100 with zero critical failures. Otherwise revise and re-check the changed parts, or reject with the reason recorded.

## Outputs
- Scored gate sheet with per-gate points, critical-failure checklist, claim ledger, link/price verification note, visual-gate result, and a ship/revise/reject verdict.

## Quality gates
- [ ] Score ≥92/100 recorded with per-gate points.
- [ ] Zero critical failures; checker verified independently.
- [ ] Claim ledger complete; hands-on/desk-researched label true; date present.
- [ ] Links official and live; prices verified; prompt complete where promised.
- [ ] Visual text scanned; disclosure checked; no guarantee language.

## Failure modes and fixes
- **Score inflation:** generous points hide a critical failure. Fix: critical list first, score second.
- **Stale price/link:** tool changed since drafting. Fix: re-open everything at QA time.
- **Identical cross-posts:** reads as mass-produced. Fix: native adaptation per platform.
- **Fake proof visual:** mock dashboard or invented stat. Fix: real capture or clearly illustrative art, or cut it.

## Generic example
A tutorial draft scores 88 (accuracy 16/20: one free-tier claim unverified). Verdict: revise. The claim is re-checked on the official pricing page, corrected, re-scored 94 with no critical failures — then it ships.

## Deterministic helper

Run `scripts/score_gate.py` for the numeric/format check named in its docstring. It is stdlib-only, read-only (except reading the file you name), and fails closed with reasons. A helper PASS never replaces the quality gates above.
