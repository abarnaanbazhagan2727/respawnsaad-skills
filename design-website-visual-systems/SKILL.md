---
name: design-website-visual-systems
description: "Create a premium, consistent visual system \u2014 type, colour, spacing, hero, social and carousel crops \u2014 that stays readable at thumbnail size on mobile and desktop. Use when designing a landing page, portfolio, product, or content template. Not for brand identity work that needs legal/trademark clearance \u2014 this system applies an identity, it does not clear one."
license: MIT
---

# Visual System and Screenshot Readiness

By RespawnSaad

## Purpose
Define reusable visual tokens and prove them in real crops: hero (desktop and mobile), 1200×630 social card, and carousel frames that remain legible when shrunk to a thumbnail or screenshot.

## When to use
- Designing a landing page, portfolio, product, or content template.
- Visuals look inconsistent across posts, pages, or platforms.
- Preparing screenshot-ready assets for sharing, press, or app stores.

## When not to use
- Brand identity work that needs legal/trademark clearance — this system applies an identity, it does not clear one.
- Using stock imagery or logos you do not have rights to as trust signals.
- Decorative redesign with no measurable readability or consistency problem.

## Inputs
- Brand colours, fonts and licences, logo files you own, sample stills, and real copy.
- Target surfaces and sizes: desktop hero, mobile hero, 1200×630 social, carousel ratio.
- Accessibility target (WCAG AA as the floor).

## Step-by-step
1. **Tokens first.** Define colour roles (background, surface, text, muted, accent), type scale, spacing steps, corner radius, and shadow style. One accent does the emphasis work.
2. **Contrast gate.** Body text meets WCAG AA (4.5:1); large display text at least 3:1. No grey-on-grey body copy, ever.
3. **Type hierarchy.** One headline idea per frame, supporting line, then detail. If everything is bold, nothing is. Minimum sizes that survive a phone screenshot.
4. **Build the crops.** Desktop hero, mobile hero, 1200×630 social card, and carousel frames from the same tokens — different compositions, same system.
5. **Thumbnail test.** Shrink each asset to roughly 10% size and view at arm's length. The core idea and headline must still read. If not, cut words and enlarge type.
6. **Screenshot test.** Capture the real page/post as a user would share it. Check clipped text, awkward crops, UI overlays, and dark/light mode where relevant.
7. **Honest imagery.** Real product, real work, or clearly illustrative art. No fake dashboards, fake reviews, borrowed logos, or stock `trust` imagery implying clients you do not have.
8. **Document the system.** One page: tokens, do/don't examples, export sizes, and file naming, so the next asset matches without guesswork.

## Outputs
- Token sheet, hero desktop/mobile, 1200×630 social crop, carousel frames, thumbnail/screenshot test captures, and a one-page usage guide.

## Quality gates
- [ ] AA contrast on all text; no clipped or overflowing copy.
- [ ] Headline readable at thumbnail size on every crop.
- [ ] Same tokens across surfaces; one accent, consistent spacing.
- [ ] Imagery rights checked; nothing implies false proof.
- [ ] Mobile-first check done on a real small screen or faithful preview.

## Failure modes and fixes
- **Grey-on-grey:** elegant on a monitor, invisible on a phone. Fix: raise contrast to AA and re-test.
- **Tiny microtext:** details die in screenshots. Fix: fewer words, larger type, move detail to the page.
- **Stock trust:** generic smiling-team photos imply a company that may not exist. Fix: show the real product or work.
- **Crop casualties:** faces/text cut by platform ratios. Fix: design per-crop safe areas, not one image stretched everywhere.

## Generic example
A coaching offer page: ink background, one amber accent, 56 px headline `Fix your first 90 days`, mobile crop keeps headline + one proof line, social card repeats the same tokens at 1200×630 and passes the 10% thumbnail test.
