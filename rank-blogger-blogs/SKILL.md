---
name: rank-blogger-blogs
description: "Set up and grow a Blogger blog for Google search on a zero budget with no plugins, covering setup, keyword research, on-page and technical SEO, indexing, tracking, backlinks, canonical discipline, and a pre-publish gate. Use when setting up a new Blogger blog, or fixing one that does not rank. Not for writing craft itself (thesis, structure, editing); use a write-blog-posts skill for that."
license: MIT
---

# Blogger SEO & Ranking

By RespawnSaad

## Purpose

Take a Blogger blog from zero to strong Google search visibility for its topics, on a zero budget, with no plugins, on a free blogspot.com address or a custom domain. Covers one-time setup, keyword research, post-writing SEO, on-page and technical optimisation, a pre-publish gate, indexing, tracking, and the flaw-fix loop. Written for someone who has never used Blogger.

Labels: **FACT** = officially confirmed by Google. **SIGNAL** = corroborated by multiple practitioner sources. **SPECULATION** = single-source or opinion; a judgement call, not a rule.

## When to use

- Setting up a new Blogger blog, or fixing one that does not rank.
- Before writing any post (keyword and intent first).
- Before publishing any post (run the pre-publish gate).
- Weekly Search Console checks and indexing triage; monthly flaw, speed, and content audits.
- Deciding between Blogger, a hosted WordPress free tier, and a writing platform.

## When not to use

- Writing craft itself (thesis, structure, editing); use a write-blog-posts skill for that.
- Self-hosted WordPress or other platforms with plugins; the mechanics differ.
- Paid SEO campaigns. This skill is the free stack only, and it never promises rankings.

## Inputs

- Blog name and topic: `[your blog name]`, `[your topic]`.
- The Google account that will own the blog.
- A fixed label plan: 5-10 topic labels for the whole blog, decided before writing.
- Optional later: a custom domain you own: `[your domain]`.

## Core rules

- **Never invent ranking data.** No keyword volume, difficulty score, boost percentage, traffic figure, or time-to-rank promise unless a tool measured it. If unmeasured, say so and quote no number.
- **Never sell a ranking hack.** Google guarantees nothing, not crawling, indexing, or ranking, even for pages that follow every rule (FACT).
- **No fake claims.** No invented credentials, awards, traffic, or earnings. Credibility comes from real experience, named sources, and visible corrections.
- **One primary keyword and one search intent per post.** Secondary phrases 3-8 maximum, only if genuinely relevant. Near-duplicate posts chasing keyword variants are scaled thin content, a named spam policy (FACT).
- **Blogger has no plugins.** There is no SEO-plugin equivalent. Everything uses Blogger settings, the theme editor, and free Google tools.
- **Ranking claims trace to official sources or carry a label.** Folklore (keyword density, word-count targets, daily-posting mandates) is called out, never taught as fact.

## The ranked key points

**Must-do, without which nothing else matters:**

1. One query, one complete, genuinely helpful post with first-hand experience. Thin content is the top killer (FACT).
2. Indexing verified, not assumed: "Visible to search engines" ON, blog verified in Search Console, `sitemap.xml` and `sitemap-pages.xml` submitted, important posts checked with URL Inspection. A page that is not indexed cannot rank (FACT).
3. One primary keyword per post, placed naturally in title, custom permalink, opening answer, and a heading. Never chase a density number; Google publishes none.
4. Unique title and unique search description per post. The description is not a ranking factor (FACT, since 2009); it earns the click.
5. Custom permalink set before publishing: short, lowercase, hyphenated, keyword-first, 3-6 words. Changing a live URL breaks the old one.
6. Internal links on every post: at least 2 in-text links to older related posts, plus links back from 1-2 older posts. Labels few and consistent (1-3 per post).
7. Leave custom robots.txt and custom robots header tags OFF unless you have a diagnosed reason. A custom robots.txt replaces the default entirely; omitting its lines silently drops them.
8. Images done properly: compress before upload, descriptive filename, alt text as the long description and title as the short description via the editor's Edit dialog (FACT, Blogger Help wording). Never keyword-stuff alt text.
9. Light, responsive theme, few gadgets. Speed work on Blogger is subtraction. Measure with PageSpeed Insights; good Core Web Vitals thresholds are LCP at most 2.5s, INP at most 200ms, CLS at most 0.1 (FACT).
10. Author credibility: About page, byline, contact route, cited sources. E-E-A-T is not itself a direct ranking factor (FACT), but trust is what the systems reward.

**Nice-to-have, after the must-dos are solid:**

11. Custom domain when ready: a branding and portability decision, not a ranking hack. Blogspot is not penalised; a custom domain gives no ranking boost (SIGNAL).
12. BlogPosting JSON-LD only after inspecting the theme; never add a second competing object. Validate in Rich Results Test. Schema cannot force indexing or rankings.
13. Update top posts honestly: substantial changes only, same URL, visible "Last updated" line. Never bump a date without a real edit (FACT).
14. Earn links, never buy them. Buying links for ranking is a spam-policy violation (FACT).
15. Canonical discipline when cross-posting: publish on Blogger first, set the canonical elsewhere pointing back. Canonical is a hint, not a directive (FACT).
16. Back up regularly (blog backup plus theme backup, and a full account export). Never keep the only copy of anything on a platform you do not control.
17. Track in Search Console weekly; fix with content, not repeated indexing requests.

## Step-by-step

### 1. One-time setup

- Create the blog with the owning account; title `[your blog name]`, address short and memorable, no keyword stuffing.
- Settings, Privacy: "Visible to search engines" ON, blog Public. Verify it; do not assume the default.
- Settings, Meta tags: enable search description, write a roughly 150-character blog summary.
- HTTPS Redirect ON.
- Pick a modern responsive theme; back up the theme before any edit; show the responsive theme on mobile, not a legacy mobile theme.
- Remove every gadget that does not serve a reader goal. Keep search, labels or navigation, about.
- Create About and Contact pages; add both to navigation.
- Add a GA4 measurement ID if you want analytics. Analytics data is not used in rankings (FACT); it is for your decisions.
- Search Console: add the exact blog address as a URL-prefix property, verify, submit `sitemap.xml` then `sitemap-pages.xml`. Blogger auto-generates both (FACT).
- Leave custom robots.txt and robots header tags OFF.
- Custom domain (optional, later): must be `www.` or a subdomain; Blogger does not serve naked domains (FACT). Add the DNS records Blogger shows, enable domain redirect and HTTPS, wait for the certificate, verify old blogspot URLs redirect, register the new domain in Search Console, submit its sitemap. Do not change theme or post URLs the same day.

### 2. Keyword research, the free stack

1. Search Console Performance, once the blog has impressions: real queries, clicks, CTR, position.
2. Autocomplete, People Also Ask, Related Searches in a private window: real phrasing, no volume, and that is fine.
3. Google Trends: relative interest and seasonality, never absolute volume.
4. Keyword Planner: estimated volume ranges from Google's own data.
5. Read the top 10 results yourself: who ranks, how thorough they are, whether a new blog could beat them. That reading is the difficulty check; no free tool gives a difficulty score.

Pick one primary phrase and 3-8 secondaries. Intent types: learn, compare, do, buy, troubleshoot. One post, one intent. Do not use density percentages, "keyword in the first 100 words", LSI keywords, or word-count targets; Google publishes none of these, and stuffing is a spam violation (FACT).

### 3. Post-writing SEO

Start from the audience problem, not a tool. Draft around one query: direct answer first, then depth, with your own test, screenshots, or data. No minimum word count; completeness is the test (FACT). Title unique and descriptive, primary phrase near the front, roughly 50-60 characters as a display guideline. Permalink custom, set before first publish. Search description unique, roughly 140-160 characters, keyword and benefit first. Images compressed (aim under 100 KB standard, under 50 KB thumbnails, a practitioner target), descriptive filenames, correct alt and title fields. At least 2 internal links with descriptive anchors, never "click here"; after publishing, link back from 1-2 older posts. Link out to reliable sources for verifiable claims. End with a 1-2 line author byline linking to About. Verify heading structure per theme: the post title should be the only H1.

### 4. Technical notes

Default robots.txt blocks `/search` and declares the sitemap; label pages live under `/search/` and are crawl-blocked by default, which is normal. Robots.txt controls crawling, not indexing or removal; use noindex for removal. If robots header tags are ever enabled, keep Home and Posts/Pages indexable and never noindex posts. Inspect rendered HTML before adding structured data. Do not lazy-load the hero image. Google is mobile-first (FACT): test on a real phone, keep mobile and desktop content identical.

### 5. Indexing

Google guarantees nothing (FACT). Expect days to weeks for a new blog, hours to days once established; treat timelines as ranges. Per new post: publish, request indexing once via URL Inspection, link from 2-3 already-indexed pages. If not indexed, read the exact status: "Discovered, currently not indexed" means wait; "Crawled, currently not indexed" usually means fix the content; duplicate-canonical statuses mean check canonicals. Do not delete and republish repeatedly, and do not resubmit sitemaps repeatedly.

### 6. Updating, backlinks, cross-posting

Refresh candidates rank around positions 6-20 or show slipping clicks. Substantial rewrite only, same URL, visible updated line; never change the Blogger post date to look fresh, because the date is in the URL. Quarterly, open the top 10 posts by clicks and fix stale facts, dead links, and internal linking. Backlinks: complete profiles where your audience is, reputable niche directories, editorial guest posts, journalist-source platforms, broken-link building, one genuinely linkable asset, genuine community participation. Avoid bought links, link exchanges at scale, automated link creation, and directory blasts; paid links must be qualified nofollow or sponsored. Disavow only with many spammy links and real manual-action risk. Cross-posting: Blogger first, canonical pointing back; detect dilution by searching an exact sentence in quotes.

### 7. Tracking loop

Weekly (30 minutes): Search Console performance and indexing; fix high-impression low-CTR titles; link orphan posts; one refresh candidate. Monthly (1 hour): gate-check the 3 weakest posts; PageSpeed on home, a post, and a label page; broken-link sweep; labels audit; backups. Quarterly: merge cannibalising posts into one winner with redirects, remove or noindex posts that add nothing, refresh the top 10. If roughly 10 genuinely improved posts still earn nothing over months, the bottleneck is distribution or topic choice, not another on-page tweak.

## Outputs

- A configured blog: privacy, meta description, HTTPS, responsive theme, labels plan, About and Contact, Search Console verified with sitemaps submitted.
- Per post: primary keyword, custom permalink, unique title and search description, internal links, correct image fields, byline.
- A weekly and monthly tracking routine with records.

## Quality gates

Pre-publish gate, CRITICAL failures block publishing: thin content; indexing blocked; keyword stuffing or clickbait title; duplicate post chasing a variant; bad slug or slug set after publishing; no internal links; missing alt text; no author signals; broken links; untouched default theme clutter; no sitemap submitted. Also verify: search description unique, labels from the fixed set (1-3), mobile rendering checked, canonical correct if cross-posted.

## Failure modes & fixes

- **Nothing ranks at all.** Check "Visible to search engines", Search Console verification, and sitemap submission before touching content.
- **"Crawled, currently not indexed" persists.** Improve the content substantially; repeated indexing requests do not fix a quality judgement.
- **Custom robots.txt broke crawling.** Restore the default by removing the custom file, or copy the default verbatim and add only the diagnosed rule, keeping the Sitemap line.
- **Date bump changed the URL.** Add a permanent custom redirect from the old URL, request indexing once, and stop bumping dates.
- **Cross-post outranks the original.** Fix canonicals and link from the copies back to the original.
- **Folklore fixes.** Density targets, meta keywords, daily posting mandates, and domain-age rules are not Google rules; ignore guides that teach them.

## Generic example

Blog: `[your topic]` tutorials. Setup completed in one sitting: privacy on, sitemaps submitted, 7 labels planned, About page written from real experience. First post targets one beginner query found via autocomplete, answers it in the first paragraphs with the author's own screenshots, uses a 4-word custom permalink, links to two planned companion posts, and is requested for indexing once. Weekly Search Console checks then decide the next topics from real queries, not guesses.
