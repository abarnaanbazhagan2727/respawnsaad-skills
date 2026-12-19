---
name: verify-ai-tool-claims
description: "Verify AI tool prices, free-tier limits, features, and availability from primary sources before publishing, using a traceable claim ledger with confidence levels and supported wording. Use when before drafting any Top-N list, tutorial, news post, agent build, or comparison that names tools. Not for pure opinion or experience pieces that make no factual tool claims."
license: MIT
---

# AI Tool Research & Verification

By RespawnSaad

## Purpose

Verify every tool claim from a primary source before it enters copy, and keep a claim ledger so any claim can be traced to a URL, a date, and a confidence level. This skill prevents the most common credibility failure in AI-tool content: publishing a price, limit, or feature that was true last month, true in another region, or never true at all.

## When to use

- Before drafting any Top-N list, tutorial, news post, agent build, or comparison that names tools.
- Whenever a price, free-tier limit, feature, model name, or availability claim is about to be written.
- On posting day: re-open the official page and re-check. Free-tier limits change without notice.
- When updating older content that quotes figures.

## When not to use

- Pure opinion or experience pieces that make no factual tool claims.
- Internal brainstorming where nothing will be published.
- As a substitute for hands-on testing: desk research verifies claims, it does not create experience.

## Inputs

- The list of claims you intend to publish (or the draft containing them).
- Target audience region and currency, if known: `[region]`, `[currency]`.
- Publication date, so re-check timing can be planned.
- Any sponsorship or affiliate relationships to disclose: `[affiliate/sponsor status]`.

## Core rules

- **Primary sources first:** official product site, changelog, documentation, pricing page, platform policy page. Independent sources are context, never the sole basis for a price or limit claim.
- **Never fabricate a test, output, speed result, or personal experience.** Label every assessment "hands-on tested" or "desk-researched". Until a real test run exists, everything is desk-researched by definition.
- **UNVERIFIED means do not publish the figure.** Use only the ledger's supported wording for that row.
- **Never quote a figure from a page that did not render** (pricing tables that fail to load, amounts stripped by the browser, "unsupported client" walls). Record the render failure, not a guess.
- **No rumours, leaks, or social-only claims as facts.** No benchmark screenshots as facts without corroboration from a primary or independently reproducible source.
- **Regional availability, currency, and date checked** for every price and free-tier claim. State the basis, for example "US list price, checked [date]"; note when a vendor prices in a different currency by default.
- **Last-checked date on every asset** that carries a price or limit claim.
- **Verify the official domain** before trusting a page; lookalike domains are a real phishing and misinformation vector.

## Step-by-step

1. **Name the claim precisely.** Write "[Tool] [Plan] is [price] per month billed annually" — not "[Tool] is cheap". Vague claims cannot be verified.
2. **Open the official page** (pricing, help, changelog, or docs). Record the URL, the source's own date if shown, your access date, and what the page actually showed — including what it did not show.
3. **Assign confidence:**
   - **HIGH** — read directly from the official page in this session.
   - **MEDIUM** — official-domain text via a search snippet, or the page loaded but the figure did not render.
   - **UNVERIFIED** — not confirmed from the official page; third-party consensus only.
4. **Write the supported wording** — the exact sentence the source supports, nothing more. If the page says "from [price]", the supported wording says "from", not the bare figure.
5. **Check at least one competing alternative** so the claim is comparative, not isolated. A price means little without the nearest rival's price and limits, verified the same way.
6. **Re-verify on posting day** for every price and limit. Log any change and correct the copy before it ships, not after a reader complains.
7. **Correct after publishing when needed.** If a fact changes, update where the platform allows and add a visible correction note with the date.

## Claim ledger (required, one per piece of content)

| # | Claim | Source URL | Source date | Access date | Confidence | Exact supported wording |
|---|---|---|---|---|---|---|
| 1 | [claim] | [official URL] | [date or "none shown"] | [date] | HIGH / MEDIUM / UNVERIFIED | [sentence the source supports] |

- One row per claim that appears in copy, on-screen text, or a visual. Visuals are claims too.
- UNVERIFIED rows: the claim must not appear as a stated figure; use the supported wording instead, for example "pricing not confirmed on the official page as of [date]".
- Keep the ledger with the content's working files so a later update starts from evidence, not memory.

## Outputs

- A completed claim ledger covering every factual tool claim in the piece.
- Copy in which every figure matches its row's supported wording.
- A "last checked [date]" line wherever prices or limits appear.
- Disclosure text for any sponsorship or affiliate link, placed before the recommendation it affects.

## Quality gates

- [ ] Every price and limit has a ledger row with an official URL.
- [ ] No UNVERIFIED figure appears as a stated price, limit, or count.
- [ ] Official domains verified; no lookalike links.
- [ ] Hands-on vs desk-researched label present and true.
- [ ] "Last checked" date present and current.
- [ ] Sponsorship or affiliate status disclosed; sponsorship never determines ranking.
- [ ] Currency and billing period (monthly vs annual) stated for every price.
- [ ] At least one competing alternative verified for comparative claims.

## Failure modes & fixes

- **Pricing page does not render the figures.** Record the failure, mark MEDIUM at best, and either find the figure on another official surface (help centre, changelog, in-app upgrade screen you legitimately access) or publish supported wording without the number.
- **Third-party sites disagree with each other.** That is the signal to go primary, not to average them. If the primary source is silent, the claim is UNVERIFIED.
- **Free tier changed between research and posting.** The posting-day re-check catches it; update copy and the ledger access date together.
- **A claim was true but regional.** Add region and currency to the wording, or drop the claim for audiences it does not apply to.
- **Temptation to imply testing.** Replace "I tested" language with the honest label and say what was actually done: read the docs, compared published limits, ran the free tier, and so on.

## Generic example

Claim intended: "Tool A is the cheapest way to do [task]."

Ledger row: Claim — "[Tool A] [Plan] costs [price]/month billed annually, with [limit] included." Source — official pricing page URL. Access date — today. Confidence — HIGH. Supported wording — "As of [date], [Tool A] lists [Plan] at [price]/month billed annually including [limit]; [Tool B] lists [price] for [comparable limit]."

Published copy uses the supported wording, carries the last-checked date, and drops the unprovable superlative "cheapest" unless every serious alternative was verified the same day.
