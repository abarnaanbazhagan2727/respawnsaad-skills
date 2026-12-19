---
name: write-webtoon-panel-prompts
description: "Write image prompts and direct generation of vertical webtoon panels with consistent characters, cinematic composition, and clean space reserved for speech bubbles. Use when generating illustrated panels for a webtoon, comic, or storyboard episode. Not for baking dialogue text into generated images."
license: MIT
---

# Webtoon Panel Prompt Director

By RespawnSaad

## Purpose
Direct AI image generation panel by panel so characters stay consistent, each frame carries one clear action, props read instantly, and empty space is reserved for lettering added later under spelling control.

## When to use
- Generating illustrated panels for a webtoon, comic, or storyboard episode.
- A character must look like the same person across 6–9 panels.
- Regenerating a flawed panel without breaking continuity.

## When not to use
- Baking dialogue text into generated images.
- Using a real person's likeness, a copyrighted character, or another creator's style identity without rights.
- Silently falling back to a weaker model when quality drops — disclose and decide instead.

## Inputs
- Locked script and panel beats, character lock (age, hair, outfit, distinguishing features), locations, props.
- Style reference you have rights to use, aspect ratio (9:16 default), bubble placement per panel.
- The best image model available to you, selected explicitly.

## Step-by-step
1. **Character lock.** Write one reusable descriptor per character: age range, face, hair, outfit, colours, one memorable detail. Paste it verbatim into every prompt; change only action and emotion.
2. **Prompt formula.** `Vertical 9:16 glossy webtoon comic panel, semi-realistic digital painting, cinematic lighting, [character lock], [location], [one action], [emotion], [camera angle], dramatic composition, clean empty space at top for speech bubble, no text, no letters, no watermark.`
3. **One action per panel.** If the beat needs two actions, it needs two panels. Props must be readable at phone size: phone, key, letter, ticket, ID card.
4. **Shot grammar.** Across 8 panels use at least 5 shot types and never repeat identical consecutive framing: extreme close-up hook, wide establishing, medium, prop insert, over-the-shoulder/POV, silent reaction, wide reversal, extreme close-up cliffhanger.
5. **Candidates.** Generate 2–3 variants per panel, 3–4 for hero/hook/cliffhanger panels. Select for continuity, anatomy, emotion, and bubble space — in that order.
6. **Repair budget.** Maximum ~4 repair tries per panel; if it still fails, rewrite the beat (simpler action, different angle) instead of burning generations.
7. **Zoom check.** Inspect hands, eyes, and props at 200%. Zero garbled text, no extra fingers, no wrong character, no accidental logos. Regenerate flawed panels; never ship a known defect.
8. **Log continuity.** Record panel number, final prompt, selected file, continuity notes, and bubble placement so later parts match.

## Outputs
- Selected panel files, final prompt per panel, continuity log, and speech-bubble placement notes, ready for lettering.

## Quality gates
- [ ] Same character recognisable in every panel; outfit and props consistent.
- [ ] At least 5 shot types per 8 panels; no identical consecutive framing.
- [ ] Clean bubble space reserved; zero generated text or watermark.
- [ ] Hands/eyes/props pass at 200% zoom.
- [ ] Best available model used explicitly; any fallback disclosed.

## Failure modes and fixes
- **Character drift:** face or outfit changes mid-episode. Fix: verbatim character lock plus a reference image where the tool supports it.
- **Garbled text:** signs and screens invent letters. Fix: `no text` in prompt, blank screens, letter later.
- **Crowded panel:** three actions compete. Fix: split the beat.
- **Endless retries:** same flaw repeats. Fix: change angle/action after the repair budget, not just the seed.

## Generic example
Panel 4 (prop insert): `…close-up of a brass key on a wet doorstep, [character lock] hand reaching in frame left, rain, cinematic side light, clean empty space at top for speech bubble, no text…` Selected variant 2 for readable key teeth and dry bubble space.
