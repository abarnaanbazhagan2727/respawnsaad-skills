---
name: track-content-experiments
description: "Run a lightweight analytics and experiment log that measures qualified conversions (enquiries, calls, sales) instead of vanity metrics, changing one variable at a time. Use for weekly reviews of a site, profile, or content channel. Use when reviewing a portfolio site, social profile, channel, or landing page weekly. Not for traffic is so low that no signal exists yet \u2014 first fix distribution/offer clarity, log baseline only."
license: MIT
---

# Analytics Experiment Log

By RespawnSaad

## Purpose

Turn analytics from a scoreboard into decisions. This skill defines one primary conversion that matters to [your brand] — a qualified direct message, booked call, enquiry, or sale — tracks the funnel that leads to it, and logs experiments so each change is tested one variable at a time with sample size noted. Vanity metrics (likes, raw views, follower count) are context, never the goal.

## When to use / not use

**Use when:**
- Reviewing a portfolio site, social profile, channel, or landing page weekly.
- Deciding whether a headline, offer, post format, or call to action actually worked.
- You keep "trying things" but cannot say what caused a result.

**Do not use when:**
- Traffic is so low that no signal exists yet — first fix distribution/offer clarity, log baseline only.
- A decision is legally/financially high-stakes and needs formal statistical testing or professional analysis.
- To justify claims to clients or audiences; a log is internal evidence, not a guarantee of future results.

## Inputs required

- Analytics access for the surface (site analytics, platform insights) — read-only is enough.
- A conversion log: date, source, qualified or not, outcome (e.g. DM → call → sale). A simple spreadsheet is fine.
- UTM parameters or equivalent source tagging for links you control.
- Current baseline: at least 1–2 weeks of numbers before the first experiment, where possible.
- The one primary conversion definition, written down (see workflow).

## Step-by-step workflow

1. **Define the conversion precisely.** Example: "Qualified DM = a message from someone in [target audience] asking about [offer] with a real project." Write what counts and what does not (spam, peers, wrong-fit enquiries logged separately).
2. **Map the funnel.** Impressions/views → profile or page visits → clicks on CTA/link → enquiries → qualified enquiries → calls/sales. Note where each number comes from; if a stage cannot be measured, say so instead of estimating silently.
3. **Tag links.** Add UTMs (`utm_source`, `utm_medium`, `utm_campaign`) to every link you place, consistently named, so sources are comparable week to week.
4. **Record the baseline.** Log at least one full week (same weekdays) before changing anything. Note external events (a viral post, a holiday, an outage) that distort the baseline.
5. **Form one hypothesis.** Format: "Changing [one variable] for [audience] will improve [funnel stage] because [reason]." One variable per experiment — headline *or* CTA *or* posting time, not all three.
6. **Set the run rules in advance.** Duration or sample size, the metric that decides, and what result means keep/revert/retest. Write them before launching; do not move goalposts after seeing data.
7. **Run and log daily/weekly.** Record raw numbers, not just percentages. Note anything else that changed mid-run (algorithm shifts, ads, mentions) as confounders.
8. **Weekly review.** Compare against baseline and the previous comparable period. Ask: did the primary conversion move? Which funnel stage moved first? Is the sample big enough to believe it?
9. **Decide and record.** Keep, revert, or retest with a bigger sample. Write the decision and reasoning in the log so future-you does not re-run the same test unknowingly.
10. **Prune vanity reporting.** In summaries, lead with qualified conversions and funnel rates; put likes/views last, labelled as context.

## Outputs

- Experiment log (table): date range, hypothesis, single variable changed, sample size, primary metric before/after, decision, confounders.
- Weekly one-page review: conversions, funnel table, top sources by qualified enquiries (not clicks), next single experiment.
- Updated baseline after each kept change.

## Quality gates checklist

- [ ] Primary conversion defined in writing; qualified vs unqualified separated.
- [ ] Exactly one variable changed per experiment.
- [ ] Sample size and date range recorded next to every claim.
- [ ] UTMs present and consistently named on controlled links.
- [ ] Decisions recorded with reasoning, including "inconclusive".
- [ ] No percentage quoted without the raw numbers behind it.
- [ ] Confounders and external events noted.

## Failure modes & fixes

- **Vanity metrics as success:** views up, enquiries flat, yet the change is declared a win. Fix: judge by qualified conversions; treat reach as a diagnostic only.
- **Tiny-sample A/B claims:** "Variant B converts 50% better" on 4 vs 6 clicks. Fix: note sample size, extend the run, or label the result inconclusive — never present it as proven.
- **Changing everything at once:** new headline, price, and posting schedule in the same week; nothing is attributable. Fix: revert to one variable, or accept the bundle as a single combined change and say so.
- **Moving goalposts:** picking whichever metric improved after the fact. Fix: pre-register the deciding metric in step 6.
- **Seasonality mistaken for skill:** a holiday spike credited to a tweak. Fix: compare like-for-like periods and log external events.
- **Survivorship in the log:** only wins recorded. Fix: log failed and inconclusive experiments too; they are the cheapest lessons.

## Generic example

[Your brand] offers a service via a portfolio page and a social profile. Baseline week: 2,100 profile views, 96 link clicks, 5 DMs, 2 qualified. Hypothesis: "Adding a specific outcome line under the profile headline will raise qualified DMs because visitors will self-select." Only the headline changes; run two weeks, same posting cadence. Result: views similar, clicks 88/week, DMs 7/week, qualified 4/week. Sample is small, so the log records "promising, keep headline, retest after next 4 weeks" — not "qualified DMs doubled, proven".
