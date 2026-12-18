---
name: speech-bubble-lettering-cover
description: Add readable speech bubbles, comic sound effects, titles, and part badges to vertical webtoon panels and covers for mobile-first short video. Use when panels are approved and dialogue is locked. Not for artwork or script is still changing — lettering last prevents rework.
license: MIT
---

# Speech Bubble Lettering and Cover

By RespawnSaad

## Purpose
Letter approved webtoon panels so dialogue is instantly readable on a phone, covers stop the scroll as small thumbnails, and clean unlettered masters remain available for fixes and localisation.

## When to use
- Panels are approved and dialogue is locked.
- Preparing a vertical episode, carousel, or cover for short-form platforms.
- Re-lettering for another language from clean masters.

## When not to use
- Artwork or script is still changing — lettering last prevents rework.
- You plan to bake AI-generated text into the image; spelling control belongs in the lettering step.
- The cover would copy another creator's identity, title treatment, or character.

## Inputs
- Approved panels at 1080×1920 (or larger master), exact dialogue per panel, speaker order.
- Font licences for dialogue and display type.
- Cover panel, episode title, and part number if serialised.

## Step-by-step
1. **Lock the script.** Proofread every word against the approved script before placing anything. Short lines win: aim for two short lines per bubble.
2. **Choose real fonts.** Dialogue in a premium rounded sans (for example a semibold humanist sans you are licensed to use); cover in a condensed display face. Never ship a default system font as the final look.
3. **Size for phones.** At 1080 px wide, dialogue roughly 42–54 px, hook text 64–84 px, labels at least 36 px. Test at actual phone size, not zoomed on desktop.
4. **Build dynamic bubbles.** Warm off-white fill, thin border, soft shadow, small integrated tail pointing to the speaker, width fitted to the text. Place on the speaker's side; never cover faces, hands, or key props.
5. **Contrast and safe zones.** Text contrast at least 4.5:1. Keep bubbles clear of platform UI: top title area, right-side action rail, and bottom caption zone.
6. **Sound effects sparingly.** Yellow comic SFX only for genuine action moments, large and short (`BANG`, `CRASH`). SFX is seasoning, not dialogue.
7. **Cover.** Dramatic panel, face occupying at least ~40% of frame height, bold white/yellow title of at most 5 words matching the first-panel hook, and a clear part badge on the cover only — not inside episode frames. Keep the composition safe for a 3:4 grid crop.
8. **Export and archive.** Lettered panels as 1080×1920 PNG/JPG; keep clean unlettered masters separately with the script.

## Outputs
- Lettered episode panels, cover image, clean masters, and a lettering note (fonts, sizes, script version).

## Quality gates
- [ ] Every word proofread against the locked script.
- [ ] Readable muted on a phone; contrast ≥4.5:1; safe zones respected.
- [ ] No bubble covers a face, hand, or story-critical prop.
- [ ] Cover readable as a small grid thumbnail; title matches the hook; ≤5 words.
- [ ] No fake logos, statistics, or copied creator identity.

## Failure modes and fixes
- **Tiny or default-font text:** looks amateur and unreadable. Fix: licensed premium fonts at the sizes above.
- **Bubble covers the action:** Fix: move to speaker side, shrink text, or split into two bubbles.
- **Part badge inside frames:** clutters every panel. Fix: badge on cover only.
- **Cover/title mismatch:** viewers feel tricked. Fix: cover promises exactly what panel 1 starts.

## Generic example
Panel 1: character recoils from a ringing phone; bubble top-left, two lines: `That number… / it called again.` Cover: same face large, title `THE CALL RETURNED`, badge `PART 2`.
