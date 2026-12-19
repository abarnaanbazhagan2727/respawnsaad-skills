---
name: deploy-cloudflare-websites
description: "Deploy a static site to Cloudflare Pages with a custom domain, HTTPS, www-to-apex (or apex-to-www) redirect, analytics, and Search Console verification, in the correct order to avoid DNS and duplicate-index problems. Use when launching or moving a static portfolio or marketing site. Not for the site needs a server/backend beyond Pages Functions \u2014 plan that architecture explicitly instead of forcing static hosting."
license: MIT
---

# Cloudflare Deploy & Custom Domain

By RespawnSaad

## Purpose

Take a built static site live on Cloudflare Pages under [your brand]'s own domain, with HTTPS working, one canonical hostname, redirects from the other hostname, privacy-respecting analytics if wanted, and search engines able to find exactly one indexable version. Order matters: deploy first, attach the domain correctly, then verify — DNS mistakes made in the wrong order cause downtime and duplicate indexed sites.

## When to use / not use

**Use when:**
- Launching a static portfolio/landing/content site on Cloudflare Pages.
- Moving an existing static site to Cloudflare or adding a custom domain to a `*.pages.dev` site.
- Fixing www/apex duplication or HTTPS problems on a Pages site.

**Do not use when:**
- The site needs a server/backend beyond Pages Functions — plan that architecture explicitly instead of forcing static hosting.
- You do not control the domain's DNS or registrar account; the domain owner must do or authorise those steps. Never ask for or handle someone's registrar password — they sign in themselves.
- Mid-incident on a production domain with email (MX) records you do not understand; map existing records first or get help, because careless DNS edits can break email.

## Inputs required

- Built static site (build output folder or connected Git repository) that has been verified locally.
- Domain name and owner access to its DNS (Cloudflare zone or external registrar DNS).
- Decision: canonical hostname — apex (`example.com`) or `www` — chosen once, used everywhere.
- Any existing DNS records to preserve, especially MX/SPF/DKIM for email.
- Analytics choice (e.g. Cloudflare Web Analytics) and Search Console access for verification.

## Step-by-step workflow

1. **Deploy to Pages first.** Create the Pages project (Git integration or direct upload), set build command/output directory, and confirm the site works fully on its `*.pages.dev` URL before touching DNS.
2. **Inventory existing DNS.** If the domain is live, export/list current records. Flag email records (MX, SPF, DKIM, DMARC) that must survive the move untouched.
3. **Add the domain to the Pages project.** In the Pages project, add the custom domain(s) — apex and `www` — and let Cloudflare create/validate the required records. If DNS is external, create exactly the CNAME/ALIAS records Cloudflare specifies at the registrar. Domain first, then DNS records as instructed — not the reverse.
4. **Wait for validation and HTTPS.** Confirm the domain status becomes active and the TLS certificate is issued. Test `https://` on both hostnames; do not announce the URL until HTTPS loads without warnings.
5. **Set one canonical hostname.** Redirect the non-canonical hostname to the canonical one (e.g. `www` → apex) with a permanent (301) redirect via Cloudflare redirect rules or Pages domain settings. Verify with a real request that only one version serves content.
6. **Align the site's own URLs.** Canonical tags, Open Graph URLs, sitemap, and internal absolute links must all use the canonical hostname and HTTPS. Rebuild/redeploy if the site config still points at `pages.dev`.
7. **Handle the `pages.dev` duplicate.** The default `*.pages.dev` URL remains reachable; ensure canonical tags point to the custom domain so search engines consolidate on it. Do not share the `pages.dev` URL publicly.
8. **Add analytics.** Enable Cloudflare Web Analytics (or your chosen tool), confirm the beacon/script is present on the live canonical domain, and verify data appears. Respect consent/privacy requirements for your audience.
9. **Verify in Search Console.** Add the domain property, verify via DNS TXT record, submit the sitemap, and request indexing for the homepage. Check coverage after a few days for duplicate-hostname indexing.
10. **Old-version plan.** If replacing an old site, redirect old URLs to their closest new equivalents (301), and noindex or remove staging/preview versions so only the canonical site is indexable.
11. **Final live check.** From a fresh browser/network if possible: homepage, key pages, contact form, HTTPS on both hostnames, redirect direction, 404 page behaviour, and mobile rendering.

## Outputs

- Live site on the canonical custom domain over HTTPS.
- Redirect from the alternate hostname (301) and canonical tags aligned.
- Analytics collecting on the canonical domain (verified, not assumed).
- Search Console domain property verified with sitemap submitted.
- DNS record inventory noting preserved email records.

## Quality gates checklist

- [ ] Site verified on `pages.dev` before DNS changes.
- [ ] HTTPS valid on apex and `www`; no mixed-content warnings.
- [ ] Exactly one canonical hostname serves content; the other 301-redirects.
- [ ] Canonical/OG/sitemap URLs use the canonical HTTPS hostname.
- [ ] Email records (MX/SPF/DKIM) unchanged and mail still flows — verify with a test message if email exists on the domain.
- [ ] Analytics verified receiving data on the live domain.
- [ ] Search Console verified, sitemap submitted, no duplicate indexable version planned.
- [ ] Old URLs redirected or a documented noindex/removal plan exists.

## Failure modes & fixes

- **DNS before domain setup:** pointing records at Pages before adding the custom domain in the project causes validation errors/downtime. Fix: follow step order — deploy, add domain in Pages, then records as instructed.
- **Duplicate indexable versions:** apex, `www`, and `pages.dev` all serving identical content splits ranking and confuses sharing. Fix: one canonical hostname, 301 for the other, canonical tags everywhere.
- **Broken email after DNS move:** MX records lost when nameservers changed. Fix: inventory first (step 2), recreate records exactly, test mail.
- **Certificate pending panic:** HTTPS errors minutes after setup are often just issuance/propagation. Fix: wait, re-check status in the dashboard, verify records match instructions before changing anything else.
- **Redirect loop:** both hostnames redirecting to each other, often from conflicting rules. Fix: keep a single redirect rule in one place; test with `curl -I` on both hostnames.
- **Stale absolute URLs:** share previews showing `pages.dev`. Fix: update site config, rebuild, and re-scrape the OG tags with a debugger tool.

## Generic example

[Your brand] launches `example.com` for a portfolio. The build is verified on `project.pages.dev`, then apex and `www` are added in Pages, DNS records created as instructed, and email MX records confirmed untouched. Apex is chosen canonical; `www` 301-redirects to it. Site config is updated so canonical/OG/sitemap use `https://example.com`, analytics is enabled and seen receiving a test visit, Search Console domain property is verified by TXT record, and the sitemap is submitted. Final check: both hostnames load over HTTPS, only apex serves content.
