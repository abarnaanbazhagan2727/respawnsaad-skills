---
name: audit-website-accessibility
description: "Audit a web page or site against WCAG 2.2 AA and Core Web Vitals before publishing, combining automated checks with keyboard, zoom/reflow, and manual review. Use before launch, after a redesign, or when fixing accessibility or speed complaints. Use when publishing or relaunching a portfolio, landing page, store, or content site. Not for you need a formal legal conformance certification \u2014 that requires a qualified auditor and assistive-technology testing beyond this skill."
license: MIT
---

# Accessibility & Performance Audit

By RespawnSaad

## Purpose

Find and fix accessibility and performance defects before real users hit them. The audit pairs automated tooling (Lighthouse, axe) with manual checks automation cannot do — keyboard flow, focus visibility, zoom/reflow, meaningful alt text, and captions — and measures Core Web Vitals against published thresholds. The output is a prioritised, evidence-backed fix list, not a score screenshot.

## When to use / not use

**Use when:**
- Publishing or relaunching a portfolio, landing page, store, or content site.
- A redesign, new component, or heavy media/animation was added.
- Users report slowness, unreadable text, or keyboard/screen-reader problems.
- You need a repeatable pre-publish gate for [your brand]'s site.

**Do not use when:**
- You need a formal legal conformance certification — that requires a qualified auditor and assistive-technology testing beyond this skill.
- The page is a throwaway internal mockup with no real audience (still run the quick checks if it may ship later).
- As a substitute for testing with disabled users; automated + manual checks reduce risk, they do not prove universal access.

## Inputs required

- Preview or production URL(s), plus the list of key templates/pages (home, pricing, contact, checkout or equivalent).
- Target standard: WCAG 2.2 AA unless a stricter requirement is specified.
- Devices/browsers that matter for the audience; at minimum one small mobile viewport and one desktop viewport.
- Any known constraints: brand colours, required fonts, embedded third-party widgets, video/audio assets needing captions.
- Access to change code/content, or a named owner who can apply fixes.

## Step-by-step workflow

1. **Scope the audit.** List the pages and user journeys to test (e.g. land → understand offer → contact/buy). Note interactive elements: menus, forms, modals, carousels, accordions, video players.
2. **Run automated scans.** Run Lighthouse (mobile and desktop) and an axe-based scan on each key page. Save the reports with date, URL, and tool version. Treat results as leads, not verdicts.
3. **Check Core Web Vitals.** Measure Largest Contentful Paint (LCP), Interaction to Next Paint (INP), and Cumulative Layout Shift (CLS) — lab data first, field data if the site has real traffic. Identify the LCP element and any layout-shifting elements by name.
4. **Keyboard-only pass.** Unplug/ignore the mouse. Tab through the whole page: focus must be visible at all times, order must match visual order, no keyboard traps, skip-link present where navigation repeats, and every interactive element reachable and operable with Enter/Space/arrow keys as appropriate.
5. **Zoom and reflow pass.** Zoom to 200% and test a 320px-wide viewport. Content must reflow without horizontal scrolling (except genuinely two-dimensional content like data tables/maps), no clipped text, no overlapping controls.
6. **Visual checks.** Verify text contrast (AA: 4.5:1 normal text, 3:1 large text and essential UI graphics), focus indicator contrast, touch target size (aim ≥44×44px where feasible; WCAG 2.2 AA minimum is 24×24px with exceptions), and that colour is never the only way information is conveyed.
7. **Media and motion checks.** Images have meaningful alt text (decorative images marked decorative), video has captions, audio has a transcript where practical, nothing autoplays with sound, and animation respects `prefers-reduced-motion` with pause/stop controls for moving content.
8. **Forms and errors.** Every input has a visible label, instructions and error messages are text (not colour alone), errors are announced and describe how to fix them, and autocomplete attributes are set for common fields.
9. **Structure checks.** One logical heading hierarchy, landmarks (header/nav/main/footer), descriptive link text (no bare "click here"), page title and language set, tables use header cells.
10. **Prioritise and fix.** Rank findings: blockers (cannot complete journey) → major (hard/confusing) → minor. Fix in code/content, then re-run the failing check to verify — never mark fixed on assumption.
11. **Report.** Produce the audit report (below) with before/after evidence for each fix and an explicit list of anything not tested.

## Outputs

- Audit report: pages tested, tools/versions, dates, findings with severity, evidence (screenshot or element reference), and fix status.
- Core Web Vitals table: LCP, INP, CLS per key page, lab vs field labelled.
- Prioritised fix list with owners.
- Explicit "not tested / residual risk" section.

## Quality gates checklist

- [ ] LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1 on key pages (lab; field data noted separately if available) — verify, do not assume.
- [ ] No critical/serious axe violations remaining, or each remainder documented with reason.
- [ ] Full keyboard journey completable with visible focus and no traps.
- [ ] 200% zoom and 320px reflow pass without loss of content or function.
- [ ] AA contrast verified for text, focus indicators, and essential graphics.
- [ ] Captions on video; alt text reviewed by a human for meaning, not just presence.
- [ ] Reduced-motion preference honoured; no autoplay sound.
- [ ] Every fix re-tested after the change; report states what was not tested.

## Failure modes & fixes

- **Automated-only pass claim:** "Lighthouse 100, therefore accessible" is false — automation catches only a subset of WCAG issues. Fix: always pair with keyboard, zoom, and content checks above, and word claims precisely ("no automated violations found on [date]").
- **Inaccessible motion:** parallax, auto-advancing carousels, or scroll-jacking causing sickness, CLS, or blocked content. Fix: honour `prefers-reduced-motion`, add pause controls, remove motion that carries no information.
- **Contrast fixed by eye:** colours that "look fine" fail AA. Fix: measure with a contrast tool; adjust the palette, not just one instance.
- **Focus outline removed for aesthetics:** `outline: none` with no replacement strands keyboard users. Fix: design a visible focus style that fits [your brand].
- **Lab scores treated as real-user truth:** lab throttling ≠ field experience. Fix: label data sources and check field data (e.g. CrUX/Search Console) when traffic exists.
- **Third-party widget ignored:** chat, booking, or consent widgets often fail keyboard/contrast. Fix: include them in scope; if unfixable, document and provide an accessible alternative path.

## Generic example

[Your brand] is launching a one-page portfolio. Audit finds: LCP 3.8s (hero image uncompressed), CLS 0.22 (web font swap), two nav links unreachable by keyboard inside a hover-only menu, and body text at 3.9:1 contrast. Fixes: compress/resize hero and preload it, reserve font space with `font-display: swap` plus size-adjust fallback, make the menu button-operated, darken body text to 7:1. Re-test: LCP 1.9s, CLS 0.03, keyboard journey passes, axe clean. Report lists captions as not applicable (no video) rather than silently omitting them.
