---
name: turn-feedback-into-fixes
description: "Turn every customer question, comment, objection, or refund into a classified, routed, fixed, and verified improvement, with a feedback log, root-cause discipline, and escalation rules, without turning every request into a product feature. Use when any customer question, comment, objection, refund request, support email, or review about a product or its content. Not for spam, bots, and abuse with no genuine signal; log and skip."
license: MIT
---

# Feedback Loop

By RespawnSaad

## Purpose

Turn every customer question, comment, objection, or refund into a classified, routed, fixed, and verified improvement, without letting every request become a product feature. Most feedback is an information gap, not a product gap; this loop finds which, fixes at the smallest effective level, and proves the fix.

## When to use

- Any customer question, comment, objection, refund request, support email, or review about a product or its content.
- After a launch, when feedback volume spikes and patterns matter more than individual messages.
- Before a product update, to decide what actually deserves to change.

## When not to use

- Spam, bots, and abuse with no genuine signal; log and skip.
- Legal disputes or compliance matters; escalate those directly (see stop conditions).
- Market research with non-customers; that is a different instrument with different biases.

## Inputs

- The verbatim feedback, in the customer's exact words, not a paraphrase.
- Source: email, comment, review, refund request, or DM.
- Date received.
- The product and listing as the customer saw them: `[product]`, `[listing copy]`, `[onboarding material]`.
- Your stated refund terms: `[refund policy]`.

## Step-by-step

1. **Capture** the verbatim feedback plus source and date. Do not paraphrase away the customer's phrasing; their words are diagnostic.
2. **Classify** into exactly one: QUESTION / CONFUSION / OBJECTION / BUG / MISSING CONTENT / EXPECTATION GAP / FEATURE REQUEST / POSITIVE SIGNAL / REFUND SIGNAL.
3. **Identify root cause.** Is this the product, the listing copy, the onboarding, a missing file, or a wrong expectation set by your content? Check the listing before blaming the product.
4. **Decide action,** exactly one: PRODUCT FIX / FAQ FIX / CONTENT IDEA / SALES PAGE FIX / ONBOARDING FIX / NO ACTION.
5. **Fix at the smallest effective level.** One fix per feedback item. Do not bundle unrelated changes; bundled fixes cannot be verified or rolled back cleanly.
6. **Verify the fix** by re-testing the exact customer scenario end to end. For listing changes, run a regression check on the listing (name, price, description, previews, download, links) before announcing anything.
7. **Log it.** Every item gets a log entry, including NO ACTION items with the reason.
8. **Reply to the customer** where a reply is owed: acknowledge specifically, state what you checked or changed, and never promise what the product does not contain.

## Classification guide

| Class | Signal | Usual action |
|---|---|---|
| QUESTION | Asking how or whether | FAQ FIX if it recurs |
| CONFUSION | Tried, got lost | ONBOARDING FIX |
| OBJECTION | Price, fit, trust concern | SALES PAGE FIX or honest NO ACTION |
| BUG | Something is broken | PRODUCT FIX |
| MISSING CONTENT | Expected material absent | PRODUCT FIX or listing correction |
| EXPECTATION GAP | Product works, promise misled | SALES PAGE FIX; fix the promise |
| FEATURE REQUEST | Wants something new | Log; build only on pattern, not volume of one |
| POSITIVE SIGNAL | Praise, result, referral | Testimonial only with explicit permission |
| REFUND SIGNAL | Wants money back | Same-day triage against stated terms |

## Quality rules

- Do not turn every request into a feature. Most requests are information gaps.
- Expectation gaps are usually fixed in the listing or content, not the product. Fix the promise, not just the thing.
- Refund signals get same-day triage, always. Check your stated refund terms before responding, and honour them.
- Positive signals feed testimonials only with explicit customer permission. Never fabricate testimonials, reviews, or screenshots.
- Honesty rules apply: never promise what the product does not contain; claims stay within what the product actually delivers.
- Reproduce the issue against the actual product files before deciding it is user error.

## Outputs

One feedback log entry per item, fields: DATE, SOURCE, VERBATIM (short), CLASS, ROOT CAUSE, ACTION, STATUS, VERIFIED. Keep the log internal, never customer-facing: `[feedback log location]`. Unresolved items stay OPEN; never mark resolved on intent.

## Quality gates

- [ ] Verbatim words captured, with source and date.
- [ ] Exactly one class and one action assigned.
- [ ] Listing and onboarding checked before the product was blamed.
- [ ] Fix is the smallest effective change, unbundled.
- [ ] Fix verified by re-testing the exact customer scenario.
- [ ] Listing fixes regression-checked before announcement.
- [ ] Log entry complete, including NO ACTION reasons.
- [ ] Customer reply sent where owed, with no unkeepable promises.

## Failure modes & fixes

- **Misclassification.** The first label is a hypothesis, not a verdict. Re-classify when new information changes the picture, and note the change in the log.
- **Fixing the product when the listing set the wrong expectation.** Always check the listing and the content that drove the purchase first.
- **Silent fixes with no log.** An unlogged fix is a future regression nobody can trace.
- **Feature creep from loud single voices.** Look for patterns across items before building; one request is data, not a roadmap.
- **Defensive replies.** Acknowledge, state what you will check, then report back. Never dismiss a genuine complaint.

## Stop conditions (escalate, do not resolve unilaterally)

- Refund disputes beyond a straightforward application of your stated terms.
- Legal or compliance concerns: advertising claims, tax, intellectual property disputes.
- Any feedback suggesting the product is fundamentally misrepresented.

## Generic example

Feedback: "I bought this for the templates but I can't find them anywhere." Capture verbatim, classify CONFUSION (or MISSING CONTENT if truly absent), check the listing promise and the delivered files, reproduce the download. Root cause: templates are inside a subfolder the onboarding never mentions. Action: ONBOARDING FIX, one line naming the folder, plus an FAQ entry. Verify by downloading fresh and following only the onboarding. Log it, reply to the customer with the exact location, and mark VERIFIED only after the re-test passes.
