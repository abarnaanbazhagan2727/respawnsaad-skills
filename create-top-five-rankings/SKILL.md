---
name: create-top-five-rankings
description: "Produce Top 5 rankings and comparisons that earn their order through explicit weighted criteria, verified evidence per entry, and an honest hands-on versus desk-researched label. Use for any ranked list or best-for claim. Use when any Top 5, ranked list, or comparison post, video, or carousel. Not for when five credible entries cannot be verified. Publish a smaller shortlist or \"options to compare\" instead."
license: MIT
metadata:
  author: RespawnSaad
  version: "1.0.0"
---

# Top 5 Rankings and Hands-on Testing

By RespawnSaad

## Purpose

Produce rankings a reader can audit: explicit criteria, verified evidence for every entry, a stated method, and an honest label for whether anything was actually tested. A ranking is a claim. This skill makes the claim earn its order.

## When to use

- Any Top 5, ranked list, or comparison post, video, or carousel.
- Any "best X for Y" claim anywhere in published copy.
- Refreshing an older ranking whose prices, features, or availability may have moved.

## When not to use

- When five credible entries cannot be verified. Publish a smaller shortlist or "options to compare" instead.
- To launder a sponsorship or affiliate preference into an editorial order.
- For a ranking of things you cannot research to the standard below; narrow the task until you can.

## Inputs

- The task and audience: best for whom, doing what, under what constraints.
- Candidate entries with official product names and URLs.
- Access for hands-on testing, or an explicit decision that this is desk research.
- Any commercial relationship with an entry, for disclosure.
- A "last checked" date for the finished piece.

## Hard rules

- Never build a Top 5 by copying another creator, repeating affiliate rankings, or picking familiar brand names without checking them.
- Never fabricate a test. If no test was run, the piece is desk-researched and says so on the asset itself, not only in fine print.
- If five credible products cannot be verified, publish a smaller shortlist such as "3 tools worth testing", or retitle to "5 options to compare". Never invent a ranking or an entry.
- Sponsorship and affiliates never determine ranking. Disclose any relationship.
- Add a "last checked" date to every ranking.
- Compare on the same task and, where practical, the same prompt or input. Save test notes and example outputs when a test is run.

## Weighted ranking criteria

Default weights. Adjust only before scoring, state the change, and apply it to every entry.

| Criterion | Weight | What it covers |
|---|---|---|
| Task performance | 30% | Does it do the stated task well |
| Ease of use | 15% | Learning curve, setup friction |
| Value and pricing | 15% | Free-tier generosity, paid step-up |
| Features and workflow fit | 15% | Integrations, fit to the task |
| Reliability | 10% | Uptime, consistency, support quality |
| Privacy, rights, and trust | 10% | Data handling, commercial-use terms |
| Availability and support | 5% | Regions, plans, docs, help |

Score each entry 0–10 per criterion, multiply by weight, total out of 100. Publish the score table or a readable summary so the reader can see why each entry sits where it does. Where evidence is thin, cap the task-performance score and say so: a desk-researched ranking cannot award full marks for performance it never measured.

## Required research per entry

- Official product name and verified official URL. Check the domain; reject lookalikes.
- Best-fit task and intended user: what it is best at, not that it is universally best.
- Current free tier, trial, pricing, credit limits, and regional availability, with currency and date checked.
- Key features and relevant integrations. No filler features.
- Limitations, output quality, learning curve, privacy and data handling, usage restrictions, known gaps.
- Hands-on tested or desk-researched, labelled per entry if mixed.
- Why it earned its position, and which reader should choose it.

## Step-by-step

### Hands-on test protocol

Use when a test is genuinely run.

1. Fix one task and one input: same prompt, same source material, for every entry.
2. Run each entry once, on the same day where practical. Save the raw output with timestamps.
3. Score outputs blind where possible against the seven criteria. Note failures, errors, and time taken.
4. Record test notes: date, product version or model, exact prompt, input, output excerpt, score.
5. Label the piece "hands-on tested" with the date, and show or link the evidence. A test that was not run is never described as one.

### Desk-research protocol

1. Build a claim ledger first: every claim, its source, and the date checked.
2. Score from documented evidence only. Mark task-performance scores as desk estimates and cap them.
3. State on the asset: "Desk-researched, last checked [date]. No hands-on test yet."
4. Retitle honestly if the evidence cannot support a strict ranking. "5 options to compare" is acceptable; a fabricated number one to five is not.

### Assembly

1. Rank by total score. Break ties with the criterion the audience cares about most, and say so.
2. Write each entry as: best-for line, key benefit, limitation, price or access note.
3. Close with how to choose: which entry for which reader, in one pass.
4. Add method, weights, label, disclosures, and last-checked date.

## Carousel or card specification

For a swipeable card format: each card carries a consistent ranking badge, entry name, "best for" line, key benefit, limitation, and access cue. First card is the hook plus task plus last-checked date. Second card is a second hook for readers who swipe once. Final card is how to choose plus one call to action. Seven to ten cards at 1080×1350 works well for portrait feeds. Keep the method and label visible, not buried.

## Outputs

- Ranked list with per-entry best-for, benefit, limitation, and access note.
- Score table or readable summary with weights.
- Method note: hands-on or desk-researched, date, test input if any.
- Disclosures and last-checked date.
- A how-to-choose closing section.

## Quality gates

- Every entry verified at its official source on the stated date.
- Every price carries currency and check date.
- Scores computed from the published weights; arithmetic re-checked.
- Desk estimates capped and labelled; no full performance marks without a test.
- Limitations present for every entry, including the winner.
- No entry included to fill the list; shortlist used when five cannot be verified.
- Commercial relationships disclosed and demonstrably not the ranking reason.

## Failure modes and fixes

| Failure | Fix |
|---|---|
| Familiar names ranked from memory | Verify each at its official source or drop it |
| Affiliate order dressed as editorial | Rank by score, disclose the relationship |
| "Tested" claimed from reading reviews | Relabel as desk-researched on the asset |
| Winner has no limitation | Research harder; every real product has one |
| Prices stale or currency-free | Re-check, add currency and date |
| Five slots, three credible entries | Publish a shortlist of three, honestly titled |
| Scores that do not match the order | Recompute; publish the table |

## Generic example

Task: "Best free tools for turning meeting notes into action items, for solo freelancers." Five candidates are desk-researched on the same date. Each is checked at its official site for free-tier limits, export options, privacy terms, and regional availability. Task performance is capped at 7 out of 10 and marked as a desk estimate because nothing was run. The published piece is titled "5 options to compare for meeting notes", carries the score table, states "Desk-researched, last checked [date]. No hands-on test yet", and closes with: choose entry A for the most generous free tier, entry B if client confidentiality matters most, entry C if you need calendar integration. A follow-up hands-on test is promised only if it will actually be run.

## Deterministic helper

Run `scripts/rank.py` for the numeric/format check named in its docstring. It is stdlib-only, read-only (except reading the file you name), and fails closed with reasons. A helper PASS never replaces the quality gates above.
