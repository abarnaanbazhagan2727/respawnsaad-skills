---
name: build-astro-websites
description: "Build a fast static portfolio or marketing site with Astro and Tailwind CSS, semantic HTML, optimised images, and minimal JavaScript via islands only where interactivity earns it. Use for portfolios, landing pages, and content sites that do not need a backend. Use when building a portfolio, one-page offer site, landing page, or small content/blog site for [your brand]. Not for the product needs authenticated dashboards, real-time data, or heavy client-side state \u2014 use an app framework instead."
license: MIT
---

# Astro Static Builder

By RespawnSaad

## Purpose

Build a premium, mobile-first static site that loads fast because it ships almost no JavaScript by default. Astro renders components to HTML at build time; interactivity is added as isolated "islands" only where a real interaction needs it. Content lives in data files so copy edits do not require hunting through markup, and every template/demo artefact is removed before launch.

## When to use / not use

**Use when:**
- Building a portfolio, one-page offer site, landing page, or small content/blog site for [your brand].
- Speed, SEO basics, and cheap static hosting matter more than app-like behaviour.
- Content changes occasionally and can go through a rebuild/redeploy.

**Do not use when:**
- The product needs authenticated dashboards, real-time data, or heavy client-side state — use an app framework instead.
- Non-technical editors must publish many times a day with no build step (consider a CMS-backed setup; Astro can pair with one, but plan that explicitly).
- You cannot verify the final build; never ship an untested `dist/` output.

## Inputs required

- Final or near-final copy (hero, sections, pricing if any, FAQ, contact CTA) — placeholder copy must be labelled as such.
- Real assets: images, logos, samples/screenshots you have rights to use. No fictional client logos, testimonials, or results.
- Domain name (or a plan to add one later) and hosting target.
- Brand basics: colours, fonts (with licences), tone.
- List of interactive elements genuinely needed (e.g. mobile menu, accordion, form) vs decoration.

## Step-by-step workflow

1. **Scaffold and configure.** Create the Astro project, add Tailwind, set site URL in config (needed for canonical/OG URLs and sitemap), enable sitemap integration if the site has multiple pages.
2. **Model content as data.** Put repeated content (services, samples, pricing tiers, FAQ, links) in typed data files or content collections. Components render from data; no hard-coded duplicates.
3. **Build semantic structure first.** One `<h1>`, logical heading order, landmarks (`header`, `nav`, `main`, `footer`), real `<a>`/`<button>` elements, labels on form fields. Style after structure is correct.
4. **Componentise sections.** Header, hero, proof/samples, offer, pricing, FAQ, CTA, footer as components with clear props. Keep each component's CSS scoped or utility-based consistently — pick one approach per project.
5. **Optimise images.** Use Astro's image tooling (`<Image>`/`<Picture>`) for responsive sizes and modern formats, set width/height to prevent layout shift, lazy-load below-the-fold images, eager-load the hero, and write meaningful alt text.
6. **Add islands sparingly.** Default to zero client JS. Where interaction is required, use the smallest island with the laziest hydration directive that works (`client:visible` or `client:idle` before `client:load`). Prefer native HTML (`<details>` for accordions) and CSS over JS where they suffice.
7. **Forms without a backend.** Point contact forms at a form-handling service or a `mailto:` fallback, with spam protection and a clear success/failure state. Test a real submission end to end.
8. **SEO and social basics.** Unique title/meta description per page, canonical URL, Open Graph/Twitter card tags with a real share image, favicon set, `robots.txt`, sitemap.
9. **Purge template content.** Search the project for demo text, stock names, fictional testimonials/logos/stats, and unused components/assets. Remove or replace every instance — fictional template proof left live is a trust and honesty defect.
10. **Build and verify.** Run the production build, preview it locally, click every link/CTA, test on a small mobile viewport, run Lighthouse, and check the shipped JS size. Fix, rebuild, re-verify.

## Outputs

- Production build output ready for static hosting.
- Source project with content in data files and a short README (how to edit copy, how to deploy).
- Verification notes: Lighthouse results, JS payload, pages/links tested, form test result.

## Quality gates checklist

- [ ] Lighthouse performance/accessibility/SEO checked on mobile; issues fixed or documented (verify — scores vary by run and device).
- [ ] No unused JavaScript shipped; every island justified by a real interaction.
- [ ] Semantic HTML: heading order, landmarks, labels, alt text reviewed by a human.
- [ ] Images responsive, dimensioned (no layout shift), hero prioritised.
- [ ] Zero template/demo content, fictional proof, or placeholder text remaining (search to confirm).
- [ ] All links, CTAs, and the contact form tested in the production build.
- [ ] Titles, meta descriptions, canonical, and OG image correct per page.
- [ ] Works with JavaScript disabled for core content and contact path, or the exception is documented.

## Failure modes & fixes

- **React/framework bloat:** importing a full UI framework for a menu toggle. Fix: native HTML/CSS first; tiny island only if needed.
- **Fictional template content left in:** demo testimonials, logos, or stats ship as if real. Fix: step 9 purge plus a text search for common placeholder words before launch.
- **Copy buried in markup:** every price change means editing five components. Fix: single data source rendered everywhere.
- **Image weight kills LCP:** multi-megabyte hero PNG. Fix: resize/compress, modern format, responsive `srcset`, preload only the true LCP image.
- **Hydration errors / content flashing:** island renders differently on server vs client. Fix: keep islands self-contained, avoid time/random values in initial render, test the production build not just dev.
- **Broken absolute URLs:** canonical/OG pointing at localhost or a staging domain. Fix: set site URL in config before final build and inspect generated HTML.

## Generic example

[Your brand] needs a one-page portfolio for a freelance service. Copy and three real sample screenshots are provided. Build: hero with one CTA, samples rendered from a data file, offer and pricing sections, FAQ as native `<details>`, contact form via a form service, zero framework JS (only a small menu script). Images go through Astro image optimisation; hero drops from 2.4 MB to 180 KB. Template testimonial section from the starter is deleted, verified by searching the build output. Lighthouse mobile is checked, form submission tested, then the build is handed to static hosting.
