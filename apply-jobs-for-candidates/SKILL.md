---
name: apply-jobs-for-candidates
description: "Apply to jobs and prepare outreach batches for a candidate with pre-submit and pre-batch gates, verified facts only, daily-limit arithmetic, and visible running and closing tallies. Use when an agent or assistant applies to jobs or sends outreach on someone's behalf. Not for the candidate has not provided verified facts or ordered role categories \u2014 collect those first."
license: MIT
---

# Delegated Job Application Gate

By RespawnSaad

## Purpose
Run delegated job applications and client outreach so every submission matches the ordered role categories and the candidate's verified facts, outreach stays inside the daily limit and reaches current named recipients, and no day closes invisible or padded with mismatched roles.

## When to use
- An agent or assistant applies to jobs or sends outreach on someone's behalf.
- Batching applications, follow-ups, or client emails against a daily limit.
- Reporting a day's pipeline work to the candidate.

## When not to use
- The candidate has not provided verified facts or ordered role categories — collect those first.
- A posting requires the candidate personally (video, identity check, account creation) and instructions say skip such jobs.
- Guessing screening answers, skills, or experience to complete a form.

## Inputs
- Verified candidate fact sheet: education, titles, dates, location, availability, equipment, internet speed, skills, work authorisation.
- Ordered role categories, excluded companies/countries, salary floor, and daily outreach limit.
- Targeting rule for outreach (for example named owners/decision-makers only).

## Step-by-step
1. **Eligibility before forms.** Read the full posting first: role category, location/authorisation limits, stated preferences, certificates, skills, internet minimums, and any mandatory video/test/sign-in step. A mismatch means skip and record the one-line reason.
2. **Category gate.** An adjacent role in the same industry is still a mismatch if it sits outside the ordered categories — even if remote and easy. If no clean role exists in reachable sources, report that lane at zero with block reasons instead of padding the count.
3. **Late mismatch = stop.** A disqualifying requirement found after filling the form still stops submission. Never submit a known mismatch to keep numbers moving.
4. **Verified facts only.** Brief any helper with facts verbatim from the fact sheet. Check every auto-parsed field (education, institution, dates, current role) before submitting; correct it or skip. Never guess a forced answer; rate skills only at levels the record supports.
5. **Pace outreach before drafting.** Count today's sent emails (new + follow-ups, cumulative across batches) before preparing more. State the arithmetic: sent today, daily limit, batch size, total after, remaining allowance. Never present a batch that crosses the limit; a request for `more` is not an override — only an explicit override after seeing count and spam risk is.
6. **Recipient gate.** Named owners/decision-makers pass; generic inboxes (`info@`, `support@`, `hello@`, `contact@`) fail when the rule says owners. Verify the domain resolves and the address is current; hold stale directory addresses. Never pad a batch to a round number.
7. **Draft gate.** Check the actual body: greeting, blank lines between short paragraphs, signature, and every content rule (solution-first, link policy, banned terms). Check old drafts against the sent folder before reusing any.
8. **Bounce honesty.** A bounced email was never delivered: correct the tally, remove the recipient from reply-waiting, and say so plainly in the same update.
9. **Verify outcomes.** Confirm each submission from its confirmation page or read-back; note any field that shipped differently. Keep submitted/skipped/held lists with reasons. If a human check blocks a filled form, say the candidate opening the link gets an empty form and send paste-ready answers.
10. **Make the day visible.** Running tally at first contact after a gap and before late-day work; closing tally before the candidate has to ask: emails sent, applications by company, social actions if ordered, prepared-and-waiting work, blocks with reasons, next lane to rotate to. Rotate sources the same day so the day never rests on one board or company, and never let a lane sit at zero when a same-day step inside standing orders exists.

## Outputs
- Submitted/skipped/held log with reasons, outreach arithmetic and recipient verification, confirmation evidence per submission, and running + closing tallies covering every ordered lane.

## Quality gates
- [ ] Every submission inside ordered categories and honestly eligible.
- [ ] Auto-parsed fields checked against verified facts; no guessed answers.
- [ ] Daily limit arithmetic stated before any batch; limit never crossed silently.
- [ ] Recipients named, current, domain-verified; bounces corrected in tallies.
- [ ] Closing tally sent unprompted, covering all lanes including zeros.

## Failure modes and fixes
- **Count padding:** adjacent roles submitted to look busy. Fix: category gate and honest zero reporting.
- **Parsed-field corruption:** form invents a degree or date. Fix: field-by-field check; skip if uncorrectable.
- **Limit creep:** each batch counted separately. Fix: one cumulative daily count, stated before drafting.
- **Invisible day:** work done but unreported reads as no work. Fix: running tally after gaps, closing tally daily.
- **Single-source day:** all applications from one board. Fix: rotate sources same day and report the mix.

## Generic example
`Sent today 7 of 10. This batch: 3 named owners, domains verified. Total after: 10. Remaining: 0 — next batch tomorrow.` Applications: 4 submitted across 3 companies, 2 skipped (degree required; video step), 1 held awaiting candidate answer.
