---
name: schedule-facebook-instagram-posts
description: "Schedule Facebook Page posts and publish Instagram posts reliably with duplicate guards and live verification before any retry. Use when a business-suite route fails, when scheduling from native composers, or when a timed publish must not double-post. Not for without approved final copy and media. Keep one caption file per slot as the single source of truth."
license: MIT
metadata:
  author: RespawnSaad
  version: "1.0.0"
---

# Facebook and Instagram Scheduling

By RespawnSaad

## Purpose

Get approved posts scheduled or published on Facebook and Instagram exactly once, at the intended time, on the intended account, with proof from the live or scheduled surface before anything is reported as done. The core discipline: a failed or stuck write can still execute later, so verification always comes before retry.

## When to use

- Scheduling a Facebook Page post.
- Publishing an Instagram post, reel, or carousel at a set time.
- Recovering from a scheduling surface that repeatedly fails.
- Any timed or automated publish where a duplicate would be worse than a late post.

## When not to use

- Without approved final copy and media. Keep one caption file per slot as the single source of truth.
- On an account you have not verified. Confirm the active Page or profile from details already shown on the surface.
- To retry blindly. Every retry in this skill is preceded by a live check.

## Inputs

- Approved caption text, verbatim, in one file per slot.
- Final media files, checked for dimensions, spelling, and completeness.
- Target account, date, time, and timezone.
- A duplicate marker: how you will recognise this exact post if it already exists, such as caption opening plus media.
- Fallback route and the human to notify if every route fails.

## Step-by-step

### 1. Pre-flight account and duplicate check

1. Confirm the active Page or profile from details already visible on the surface. Avoid account-switcher clicks purely to verify identity where they risk dropping the session; verify from what is shown.
2. Check existing scheduled posts and recent live posts for this exact caption and media. Never re-upload the same post.
3. Confirm the slot time and timezone in writing before touching a composer.

### 2. Facebook: schedule from the Page composer

1. Use the native Page composer on the platform's own site as the first route when a business-suite route has repeatedly failed in your environment. Do not keep retrying a proven-failing route without a new mechanism; repeated retries prove the same failure.
2. Paste the approved caption verbatim from the slot file. Fix copy in the file first, never by editing live text after scheduling.
3. Attach media through the composer's visible drop zone or upload button. Avoid hidden file controls that can misroute an image into a different creator flow, such as a reel creator, with nothing published.
4. Set the scheduled date and time, confirm public visibility, and submit once.
5. Verify in the scheduled-posts view: scheduled time, visibility, attached media, and verbatim caption all match the slot file.

Fallback: a duplicate-guarded timed publish through an official API or approved tool, only when the composer route fails. The timed run must check for an existing scheduled or live copy and skip itself if found.

### 3. Instagram: timed publish with a duplicate guard

Where native scheduling is unavailable or unreliable in your tooling:

1. Prepare a timed publish run for the exact fire time, carrying the approved caption and media.
2. The run first checks the profile's recent posts and any scheduled list for this exact post. If already scheduled or live, it skips itself and logs the skip.
3. Publish once.
4. Verify on the live profile surface.

An error result from a publish tool does not prove the publish failed. Posts have gone live behind error responses. Always check the profile posts list after an error, before any retry.

### 4. Verify before retry or report

- Re-read the live or scheduled surface before any retry. Stuck writes can fire minutes or hours later.
- Report a scheduled time or live link only after verifying it in the scheduled list or on the live surface.
- If every route fails, leave the slot unscheduled and report the blocker plainly, with what was tried. Do not return to a retired route out of desperation, and never schedule at the wrong time just to clear the slot.
- If a time picker or composer control renders broken, save a draft with all fields set where possible and retry later; interface bugs often clear. A correct draft beats a wrong-time publish.

## Outputs

- Verified scheduled slot: account, time with timezone, caption, media, and where it was verified.
- Or a verified live link.
- Or a plain blocker report: routes tried, evidence, and what a human needs to do.
- A log entry per slot so the next run can duplicate-check against it.

## Quality gates

- Correct account confirmed from visible details.
- Duplicate check passed before scheduling and before any retry.
- Caption verbatim from the slot file; media attached and correct.
- Scheduled time, timezone, and visibility verified in the scheduled view.
- Live post verified on the profile or Page surface before reporting.
- No retry issued on the basis of an error message alone.

## Failure modes and fixes

| Failure | Fix |
|---|---|
| Business-suite scheduling fails repeatedly | Retire that route in your environment; use the native Page composer, revisit only with a new mechanism |
| Account switcher drops the session | Verify identity from visible surface details instead |
| Hidden file control misroutes media | Use the visible drop zone; verify attachment before submitting |
| Publish tool returns an error | Check the live profile first; the post may already be live |
| Stuck write executes later | Duplicate-guard every timed run; re-check before retrying |
| Time picker renders empty or rejects input | Save a complete draft, retry later, never publish at the wrong time |
| Every route fails | Leave unscheduled, report the blocker with evidence |

## Alternatives

- Owner-device posting when the owner is available, with the duplicate-guarded timed run kept as backup so the slot still has a fire time. The guard prevents a double post if both fire.
- Official platform APIs or approved partner schedulers where available and permitted, subject to the same duplicate and verification gates.

## Generic example

A Page post is due at 18:00 with an approved caption file and one image. Pre-flight confirms the correct Page from the composer header and finds no matching scheduled or live post. The business-suite route has failed three times in this environment, so the post is scheduled from the native Page composer: caption pasted verbatim, image attached through the drop zone, 18:00 set, public visibility confirmed. The scheduled-posts view shows the correct time, image, and caption, and that verification is logged. The matching Instagram post uses a timed publish at 18:05 guarded by a profile check; the tool returns an error, the profile is checked, the post is already live, and no retry is sent.
