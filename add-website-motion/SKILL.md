---
name: add-website-motion
description: "Add CSS-first motion to a website that explains and guides attention without blocking content, causing layout shift, or harming keyboard and reduced-motion users. Use GSAP or similar only for a signature timeline that CSS cannot do cleanly. Use when A portfolio/landing page feels static and motion can clarify hierarchy or demonstrate the product (e.g. hover preview of work). Not for content is urgent/transactional (checkout, emergency info, forms) \u2014 speed and clarity beat delight there."
license: MIT
---

# Motion With Restraint

By RespawnSaad

## Purpose

Use motion as communication, not decoration: reveal structure, show cause and effect, preview what a click does, and make [your brand]'s site feel crafted — while never delaying the call to action, shifting layout, trapping keyboard users, or making motion-sensitive visitors ill. CSS transitions and animations are the default; a JS animation library is reserved for one signature timeline that genuinely needs sequencing.

## When to use / not use

**Use when:**
- A portfolio/landing page feels static and motion can clarify hierarchy or demonstrate the product (e.g. hover preview of work).
- Adding scroll reveals, hover states, accordion/menu transitions, or a hero entrance.
- Auditing existing animation for performance/accessibility harm.

**Do not use when:**
- Content is urgent/transactional (checkout, emergency info, forms) — speed and clarity beat delight there.
- Motion would be the only way information is conveyed (e.g. text that only appears mid-animation).
- You cannot test with keyboard and reduced-motion settings; untested motion ships broken.

## Inputs required

- Components/sections to animate and the story beat each animation serves ("guide eye to CTA", "preview sample on hover").
- Performance budget: interaction responsiveness must stay healthy (INP ≤ 200ms target; verify by measurement).
- Brand motion character: durations/easing family, or permission to define a small token set.
- Accessibility requirements: `prefers-reduced-motion` behaviour, pause controls for any auto-moving content.

## Step-by-step workflow

1. **Name the job of each animation.** If you cannot state what it explains or guides, delete it. Keep a short inventory: element, trigger, purpose, duration.
2. **Define motion tokens.** A small set: durations (e.g. 150ms micro, 300ms standard, 600ms hero), easings (ease-out for entrances, ease-in for exits), and distance limits. Consistency reads as premium; random timings read as noise.
3. **CSS first.** Transitions for hover/focus/state changes, keyframes for entrances, `transform` and `opacity` only for smooth compositing. Avoid animating width/height/top/left (layout thrash and CLS).
4. **Scroll reveal carefully.** Use IntersectionObserver (or CSS scroll-driven animations where support is verified) to reveal once, subtly (small translate + fade). Content must be visible if JS fails or the observer never fires — never leave opacity-0 content stranded.
5. **Hover previews with intent.** Preview-on-hover (e.g. sample thumbnail → motion preview) must not shift layout, must also work on focus for keyboard users, and must not autoplay sound. On touch devices, the tap target itself must work without hover.
6. **Reserve GSAP for the signature moment.** One sequenced timeline (hero build, product story) may justify a library. Load it lazily/deferred, keep it off the critical path, and ensure the page is complete and usable before it loads.
7. **Honour reduced motion.** `@media (prefers-reduced-motion: reduce)`: remove parallax, large translations, and auto-playing movement; keep instant state changes or gentle opacity only. Test with the setting actually enabled.
8. **Protect the CTA and keyboard.** Nothing animates over or delays the primary CTA; focus states are instant and visible; animated menus/accordions manage focus correctly and close with Escape.
9. **Measure.** Check INP/responsiveness on a mid-range mobile profile, watch for CLS from late reveals/fonts/images, and profile long tasks if a library is used. Verify — do not assume smoothness from a desktop preview.
10. **Final pass at phone size.** Scroll the whole page on a small viewport: no sickness-inducing parallax, no content jumping, no reveal that arrives after you have already read past it.

## Outputs

- Motion inventory (element, trigger, purpose, duration/easing).
- CSS/token implementation plus any justified library usage, lazily loaded.
- Reduced-motion variant verified.
- Performance check notes (INP/CLS observations, device profile used).

## Quality gates checklist

- [ ] Every animation has a stated purpose; decorative-only motion removed.
- [ ] Only `transform`/`opacity` animated; no layout-property animation.
- [ ] `prefers-reduced-motion` honoured and tested enabled.
- [ ] Keyboard: focus visible instantly, hover effects mirrored on focus, Escape closes overlays.
- [ ] No autoplay sound; pause/stop for auto-moving content.
- [ ] CTA never blocked, delayed, or moved by animation.
- [ ] CLS stays ≤ 0.1 and interactions feel responsive on mobile profile (verify by measurement).
- [ ] Content fully visible/usable with JS disabled or animation failed.

## Failure modes & fixes

- **Parallax sickness:** background layers moving at different speeds, scroll-jacking. Fix: remove or reduce to near-imperceptible; always disable under reduced-motion.
- **CLS from reveals:** elements start collapsed/offset and push content. Fix: animate transform/opacity only, reserve space, reveal in place.
- **Blocked CTA:** hero animation sequence delays the button or an overlay intercepts clicks. Fix: CTA present and clickable from first paint; animation enhances around it.
- **Stranded invisible content:** reveal-on-scroll leaves below-fold content at opacity 0 when JS fails. Fix: no-JS fallback visible; observer adds enhancement class only.
- **Library bloat for a fade:** shipping a large animation library for two transitions. Fix: CSS handles it; library only for the signature timeline.
- **Hover-only information:** meaning available only on mouse hover. Fix: mirror on focus, and ensure touch users get the content by tap or by default.

## Generic example

[Your brand]'s portfolio: hero headline fades/translates 12px over 600ms ease-out, CTA is clickable immediately, sample cards lift 4px on hover/focus with a muted preview that does not resize the card, section headings reveal once on scroll. No parallax. Under reduced-motion, all translation is removed and previews do not autoplay. One GSAP timeline sequences the hero sample strip; it loads deferred and the page is complete without it. Mobile check confirms no layout shift and responsive taps.
