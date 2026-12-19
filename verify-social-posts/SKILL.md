---
name: verify-social-posts
description: "Verify social posts before and after publishing across platforms, with correct-account checks, duplicate detection, byte-for-byte caption comparison, media and formatting checks, uncertain-write handling, lag re-reads, and concurrent-run guards. Use when before publishing or scheduling any post, on any platform. Not for as a substitute for reviewing content quality before it is approved. QA proves fidelity, not merit."
license: MIT
---

# Post-Publish QA

By RespawnSaad

## Purpose

Make sure what went live is exactly what was approved, on the correct account, exactly once. Publishing tools fail in both directions: reported failures that actually landed, and reported successes that posted the wrong text to the wrong place. This skill verifies against the live surface, never against the tool's own report alone.

## When to use

- Before publishing or scheduling any post, on any platform.
- Immediately after publishing, to verify the live result.
- Before republishing anything whose earlier attempt was blocked, stuck, or reported failed.
- When multiple runs, people, or automations publish to the same accounts.

## When not to use

- As a substitute for reviewing content quality before it is approved. QA proves fidelity, not merit.
- To delete or edit live content automatically. Deletions need explicit human approval.
- To bypass platform limits. If a platform rate-limits or blocks, stop and queue; never route around it.

## Inputs

- The approved caption file per slot, the single source of truth: `[caption file]`.
- The media file named in the batch, confirmed to open without corruption.
- Target account identity per platform: `[account name]`, `[page or profile id]`. Where duplicate or similarly named pages exist, record the exact ID that is the verification target and never verify against the duplicate.
- Published log and day-counts file: `[published log]`, `[day counts]`.
- Platform rules for links and hashtags in the body: `[platform link rules]`.

## Check before you publish

1. Open the correct account first and confirm the account name and page or profile ID before touching any publish or schedule control.
2. Read the recent posts on that exact account before publishing or scheduling anything.
3. Compare the slot's caption and media against those recent posts; stop if the same caption or media is already live.
4. Re-read the caption file at publish time and confirm it is the latest fixed version, not an earlier draft.
5. Confirm the media file matches the caption and opens without corruption; confirm dimensions and duration suit the platform.
6. Confirm the session is signed in as the correct account; if signed out, stop and report the blocker rather than improvising a login.
7. Check whether another publish or engagement run is active; read the published log and day counts and note the most recent write time before your first write.
8. Write one pre-publish record for the slot naming the account checked and the duplicate-check result.

## Verify after you publish

1. Open the live URL returned by the publish call; if none was returned, fetch it from recent posts on the verified account.
2. Compare live text with the caption file byte for byte; fail the post on any hashtag or wording mismatch.
3. Check images load at full size and video plays for the full source duration.
4. Check links appear only where the platform allows them, in the intended place (body, first comment, or self-reply), never as a raw link where the platform penalises or breaks it.
5. Check formatting for literal asterisks, broken unicode, and collapsed line breaks; fail on any corruption.
6. Confirm public visibility through a read that does not rely on the owner session where possible.
7. Check recent posts again for an accidental duplicate; a duplicate is a defect.
8. Verify the product comment or self-reply on product posts, with the exact URL in the correct place.
9. Write one verification record per post: date, platform, status, URL, problem if any. Log each write immediately after it lands so a later run can see it.

## Handle failures

- Stop the batch on any defect; do not continue to the next slot until it is resolved or explicitly waived by the account owner.
- When a publish result is uncertain, check the live surface first; never retry a publish before that check.
- Treat a failed or stuck write as possibly delivered later. Connector and browser writes reported as failed can fire minutes or hours afterwards, and an error response does not prove the post failed. Re-check recent posts, profile, and comments before republishing any deferred or blocked slot; a duplicate is worse than a late publish.
- Ask for approval before deleting any live post; never delete automatically.
- Stop after three genuine verification attempts when a live post cannot be reached, and report the blocker with what was tried.

## Re-read after a lag before any second delivery

- Treat a zero-result guard check as unverified, not proof of absence, when an earlier run may already have delivered the same slot without a report.
- Read nested replies in the thread itself, not only the top-level recent-posts list, before publishing a threaded reply.
- Wait for the threaded surface to settle and re-read the live thread a second time after a short delay when the first read shows no matching reply.
- Check the published log and any delivery record for the slot before a second delivery attempt.
- If the second read still cannot confirm absence, stop and report the slot as unverified instead of publishing a second copy.
- Record both reads, with times and results, in the pre-publish record.

## Guard against concurrent runs

- Check for another active run before starting yours.
- If the log shows a write by another run in the last 15 minutes and ownership of the slot is unclear, stop and report the collision.
- Re-read the day-counts file immediately before each post or reply, not once at the start.
- Re-read the live thread immediately before each threaded reply; stop if a matching reply is already there.
- Never assume a cap has headroom from a count read before another run started.

## Scheduling notes

Schedule inside each platform's native scheduler where possible, and verify the slot in that platform's scheduled list rather than trusting a schedule command's success message. Keep one caption file per slot as the single source of truth and fix copy there, not in live text. Track each destination separately so recovering one failure cannot duplicate a post that already succeeded elsewhere. For pin-style platforms, check recent pins before publishing and verify the live pin afterwards.

## Outputs

- One pre-publish record per slot: account checked, duplicate-check result, read times.
- One verification record per post: date, platform, status, URL, problem.
- Updated published log and day counts, written immediately after each landing.

## Quality gates

- [ ] Correct account and ID confirmed before any publish control was touched.
- [ ] Recent posts read; no duplicate caption or media live.
- [ ] Caption file re-read at publish time; latest version used.
- [ ] Live text matches caption byte for byte; media loads and plays fully.
- [ ] Links and hashtags exactly where the platform expects them.
- [ ] Public visibility confirmed without relying only on the owner session.
- [ ] No accidental duplicate in recent posts after publishing.
- [ ] Records written for both checks, including any lag re-reads.

## Failure modes & fixes

- **Wrong page or account.** Stop before publishing; switch to the recorded target ID and restart the checks. Verification against a duplicate page proves nothing.
- **Error response but post is live.** Trust the live surface. Log it as published, verify fully, and do not retry.
- **Stuck write lands late.** The pre-republish live check catches it; cancel the replacement and verify the landed post instead.
- **Caption corruption (asterisks, broken unicode, collapsed breaks).** Fail the post, fix the caption file, and correct live text only through approved editing; never silently repost.
- **Concurrent run collision.** Stop, report, and let one run own the slot; re-read counts and threads before resuming.

## Generic example

Slot: one carousel to two platforms. Pre-check confirms the correct page ID, reads recent posts, finds no duplicate, re-reads the caption file. Publish to platform one returns an error; live check shows the post is actually live, so it is verified byte for byte and logged, not retried. Platform two publishes cleanly, scheduled-list entry confirmed, live URL verified, visibility checked logged-out. Both records filed; batch continues only after both pass.
