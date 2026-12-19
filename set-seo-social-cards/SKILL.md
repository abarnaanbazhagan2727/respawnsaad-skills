---
name: set-seo-social-cards
description: "Set title, meta description, canonical, structured data, Open Graph and social cards so pages are understood by search engines and preview correctly when shared. Use when launching or redesigning a website, landing page, portfolio, blog, or product page. Not for private, staging, login, or checkout pages that should be noindex."
license: MIT
---

# SEO and Open Graph Social Card

By RespawnSaad

## Purpose
Make every public page carry correct, server-rendered metadata: title, description, canonical URL, structured data, and a 1200×630 social preview image that renders on search and social platforms.

## When to use
- Launching or redesigning a website, landing page, portfolio, blog, or product page.
- A shared link shows the wrong title, image, or no preview.
- Adding structured data for an article, product, FAQ, or organisation.

## When not to use
- Private, staging, login, or checkout pages that should be `noindex`.
- You cannot control the page head or hosting — fix that first rather than injecting tags with client-side scripts.
- Guaranteeing rankings: metadata helps understanding and presentation; it does not guarantee position.

## Inputs
- Canonical domain and URL for the page (one preferred version).
- Page title, one-sentence description, author/organisation name as `[Your Brand]`.
- Hero/social image source, alt text, and brand colours.
- Page type: article, product, profile, or website.

## Step-by-step
1. **One canonical URL.** Decide apex vs `www`, trailing slash, and http→https redirect. Every variant redirects or canonicalises to one absolute HTTPS URL.
2. **Title and description.** Unique title (roughly 50–60 characters where practical), meta description that states the real offer in one or two sentences. No keyword stuffing, no invented claims.
3. **Server-render the tags.** Put title, description, canonical, Open Graph, and Twitter/X card tags in the raw HTML head. JavaScript-injected tags are missed by many crawlers and preview tools.
4. **Open Graph set.** `og:title`, `og:description`, `og:type`, `og:url` (canonical), `og:image` as an absolute HTTPS URL, plus image width/height and alt text.
5. **Social image.** Export 1200×630, keep key text inside safe margins, large enough to read as a thumbnail, file under 5 MB (smaller is better), no tiny microtext.
6. **Structured data.** Add valid JSON-LD matching visible page content only — Article, Product, FAQ, or Organization. Never mark up reviews, prices, or ratings that are not real and visible.
7. **Sitemap and robots.** List canonical public URLs in the sitemap; robots rules must not block pages or the social image. Keep staging and private routes out.
8. **Verify.** Fetch the raw HTML, validate structured data, and run the URL through the relevant platform preview/debug tools. After a fix, force a re-scrape; old previews are cached.

## Outputs
- Raw-HTML metadata block, 1200×630 social image, valid JSON-LD where appropriate, sitemap/robots updates, and a verification note with date checked.

## Quality gates
- [ ] Canonical is absolute HTTPS and matches the preferred host.
- [ ] `og:image` is absolute HTTPS, loads without login, under 5 MB, 1200×630.
- [ ] Tags present in raw HTML, not only after scripts run.
- [ ] Structured data matches visible content; validator passes.
- [ ] Preview checked on at least one social platform after cache refresh.

## Failure modes and fixes
- **JS-injected tags:** crawler sees an empty head. Fix: server-render or pre-render metadata.
- **Cached preview:** platform shows the old image. Fix: use its debugger/re-scrape, or version the image URL.
- **Wrong canonical:** duplicate or staging URL indexed. Fix: one canonical, redirects, sitemap cleanup.
- **Relative image path:** preview breaks off-site. Fix: absolute HTTPS `og:image`.

## Generic example
`<title>[Service] for [Audience] | [Your Brand]</title>` with canonical `https://example.com/service/`, `og:image` `https://example.com/images/service-og-1200x630.jpg`, and Article JSON-LD only if the page is genuinely an article.

## Deterministic helper

Run `scripts/check_meta.py` for the numeric/format check named in its docstring. It is stdlib-only, read-only (except reading the file you name), and fails closed with reasons. A helper PASS never replaces the quality gates above.
