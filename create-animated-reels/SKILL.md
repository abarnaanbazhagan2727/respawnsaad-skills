---
name: create-animated-reels
description: "Produce a premium 30-second vertical animated reel (1080x1920) frame by frame, where every effect must explain, emphasize, transition, reset, emote, prove, or clarify, with storyboard, sound design, technical QC, and a pre-publish QA gate. Use when A short vertical video needs designed motion rather than raw footage: explainers, step-by-step tutorials, before/after reveals, checklist builds. Not for talking-head or live-action content where a camera recording is the honest format."
license: MIT
---

# Animated Reel Pipeline

By RespawnSaad

## Purpose

Produce a premium 30-second vertical reel that earns watch time through motion with purpose. Every effect must EXPLAIN, EMPHASIZE, TRANSITION, RESET, EMOTE, PROVE, or CLARIFY — or it is removed. One reel equals one idea.

## When to use

- A short vertical video needs designed motion rather than raw footage: explainers, step-by-step tutorials, before/after reveals, checklist builds, product walkthroughs.
- The message must work sound-off, on a phone, at arm's length.
- You want a reproducible, code-rendered pipeline (deterministic frames) instead of a timeline editor.

## When not to use

- Talking-head or live-action content where a camera recording is the honest format.
- Long-form video; this pipeline is tuned for roughly 30 seconds (scale the frame budget if you change duration, and re-check pacing).
- Anything whose claims you cannot source. Motion never rescues an unverified claim.

## Inputs

- One idea and one hook. Structure: IDEA, HOOK, LOCK-IN, VALUE, PAYOFF, CTA.
- A claims source: the document or notes every on-screen statement must trace to. If a claim is not in the source, it is not said. Use `[claims source]`.
- Background or hero images, generated or photographed, confirmed to exist on disk before scripting. Regenerate or reshoot any defective asset; never script around a missing file.
- A music track (instrumental bed) plus an SFX intent map: which moments get sound and why.
- Brand tokens, configurable: `[palette]`, `[display font]`, `[body font]`, `[mono font]`. Defaults that work well: near-black ground `#0A0A0C`, warm accent `#FFC933`, soft white `#F5F2EA`; a condensed display face (for example Anton), a clean grotesque (Space Grotesk, Inter, or Manrope), and a mono for labels (IBM Plex Mono). Substitute your own brand tokens freely; keep the discipline, not the colours.
- Output directory: `[project]/reel-[NN]-[slug]/`.

## The brief (write before building)

Every reel starts as a written brief with no "TBD" in any section:

- `<inputs>` — idea, hook, claims source, assets, music.
- `<direction>` — the one formal idea, visual system, palette and type roles.
- `<retention>` — frame-1 hook, open loop, payoff timing, sound-off readability, save-worthy moment.
- `<structure>` — scene list with timings that sum to the duration.
- `<save-design>` — why a viewer would save or share this, designed in, not hoped for.
- `<text-system>` — locked copy, type roles, maximum words per scene, overlap prevention.
- `<build>` — render approach, easing tokens, transition choices per scene.
- `<gotchas>` — known risks: asset defects, audio clipping, platform limits.
- `<start>` — the first concrete production step.

Craft principles to adopt: taste expressed as numbers (durations in milliseconds and frames, not adjectives), music-first beat grids, one formal idea per film, restraint as the flex, and verification loops at every stage.

## Step-by-step

0. **Pre-flight.** Re-read your motion rules (easing tokens, build phases, transition grammar, timing budgets) and your colour/QC rules before production. Building from habit without checking the system is a defect. The storyboard must cite the purpose each effect serves. A QA pass that checks only technical correctness, without asking "does this look premium?", is invalid.
1. **Storyboard** (`storyboard.md`): scenes with timing, on-screen text, visual, SFX, and the PURPOSE of every effect. No effect without purpose. Visual change every 2-4 seconds; karaoke-style captions if voiceover is present; b-roll and screenshots must prove something, not decorate.
2. **Script the render** (`animate.py` or equivalent): frame-by-frame rendering at 1080x1920, 30fps; 30 seconds equals 900 frames. A Python imaging library (for example Pillow) gives deterministic, reviewable frames. Staggered text reveals, progress/step animations, CTA pulse at the end.
3. **Assets**: image-to-motion workflow — stills become animated backgrounds via pan, zoom, or parallax with intent. Real screenshots, before/after pairs, and annotated work are preferred over decoration. Confirm every file exists before scripting; never reference a missing asset.
4. **Motion and typography**: maximum two font families per reel. Follow the easing tokens and timing budgets in the companion animate-video-graphics skill if you use it; otherwise lock five tokens (enter, hero enter, move, exit, pop) and reuse them for series consistency.
5. **Sound**: instrumental bed ducked under SFX moments; SFX only where the storyboard calls for them; never decorative audio. Something should land on the beat for the first 8 seconds; stillness is rationed.
6. **Assemble** with ffmpeg: frames to video, mix music and SFX, apply your locked colour grade at final encode (see the companion color-grade-videos skill).
7. **Technical QC**: mean volume approximately -15 dB, max at or below -1 dB; verify exact duration; spot-check frames at scene boundaries, anticipation, overshoot, and settle points.
8. **QA gate** (below): must pass in full before any publish step.
9. **Captions**: one caption file per platform (`caption-[platform].txt`), written natively for each platform's link and hashtag rules. No markdown bold markers in captions unless the platform renders them.
10. **Export and publish**: only after the finished reel has been reviewed and approved by whoever owns the account. Then verify live on each platform (see the companion verify-social-posts skill).

## Outputs

- `reel-[NN]-[slug].mp4` (1080x1920, 30fps, graded, faststart).
- `cover.jpg` — a designed cover frame, text legible at thumbnail size.
- `storyboard.md` and the render script, kept for reproducibility.
- One caption file per target platform.
- QC record: technical numbers plus QA checklist result.

## Quality gates

- [ ] Frame 1 passes the retention test: the hook reads instantly, sound off.
- [ ] One idea only; every effect has a stated purpose.
- [ ] Every claim traces to the claims source; practice or illustrative examples are labelled as such.
- [ ] No fabricated sales, clients, testimonials, screenshots, or revenue.
- [ ] Text readable on a phone at arm's length; contrast at least 4.5:1.
- [ ] Audio: mean approximately -15 dB, max at or below -1 dB, no clipping.
- [ ] Duration and dimensions exact; frames spot-checked at scene boundaries.
- [ ] Colour grade applied once at final encode; numeric QC recorded.
- [ ] Captions written per platform; no broken formatting characters.
- [ ] Duplicate check done: this reel is not already live on any target account.

## Failure modes & fixes

- **Weak hook.** Stop. Rebuild the concept; do not animate a weak idea hoping motion saves it.
- **Asset missing or defective at script time.** Regenerate or reshoot before scripting. Never reference a file you have not confirmed exists.
- **Audio clipping or hot mix.** Re-mix and re-measure; never ship hot audio.
- **QA failure.** Reject, rebuild, QC again. Do not patch around a failed gate.
- **Platform upload error (for example an HTTP 400 on staging).** Retry at most once per run, log it, and verify on the live surface before any further attempt — a failed-looking write can still land later, and a duplicate is worse than a delay.
- **Decorative slideshow feel.** Replace decoration with proof: real screenshots, annotated steps, before/after. If a scene proves nothing, cut it.

## Generic example

Idea: "Three settings that fix blurry screen recordings." Hook frame: "Your recordings are blurry for 3 fixable reasons." Scenes: hook (0-3s), setting one with annotated screenshot (3-11s), setting two (11-19s), setting three (19-26s), payoff recap checklist (26-29s), CTA (29-30s). Each setting scene uses a mask-rise text reveal, a zoom into the real settings panel, and one SFX tick on the value change. Captions carry the full steps so the reel works muted and is worth saving.
