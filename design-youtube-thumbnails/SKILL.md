---
name: design-youtube-thumbnails
description: "Design, render, and test high-click-through YouTube thumbnails for long-form and Shorts from supplied artwork and a title. Use when making, reviewing, or iterating thumbnail copy, layout, or title-plus-thumbnail packaging. Not for to package a claim the video does not deliver."
license: MIT
metadata:
  author: RespawnSaad
  version: "1.0.0"
---

# YouTube Thumbnail Design

By RespawnSaad

## Purpose

Design a thumbnail that earns the click and the watch. A thumbnail that wins clicks but loses viewers loses where it matters: platforms optimise for expected watch time per impression, and test winners are picked by watch-time share, not click-through rate alone.

## When to use

- Making or reviewing a long-form 16:9 thumbnail.
- Designing a vertical Shorts thumbnail and its matching first frame.
- Iterating packaging when impressions are healthy but click-through is weak.
- Planning a controlled title or thumbnail test.

## When not to use

- To package a claim the video does not deliver.
- As a substitute for fixing a weak opening; Shorts feeds autoplay, so the first frame matters more there.
- With artwork you have no right to use, or a person's likeness used misleadingly.

## Inputs

Gather, do not guess:

- Video title, duration, format, and topic.
- Hero asset as a real file. Do not re-render a hero subject with a generative model; likeness drifts and text hallucinates.
- Brand tokens if any: font, accent colour, wordmark placement.
- What the video actually contains: payoff, people, counts, outcome. The thumbnail must not claim what the video does not show.
- Eligibility facts for Shorts custom thumbnails in the actual account, checked before designing around an upload field that may not exist.

## Evidence hygiene

Tag every number with provenance: official help page, named study with sample size, vendor claim, or estimate. When sources disagree, for example on whether faces help, report the disagreement instead of picking one silently. Vendor lift figures are self-reported and directional only, never factual.

## Step-by-step

### 1. Research before pixels

- Search the exact title query on the platform. Record the top 10 thumbnails: hook words, count claims, colour, layout, views, age.
- Note the dominant pattern and the gap nobody is using.
- Flag disputed facts as disputed. Never put an unconfirmed count, identity, or outcome on a thumbnail. Never label a person as someone they are not.

### 2. Long-form design rules

Fail closed on this checklist:

- [ ] 1280×720 minimum, 16:9, sRGB, JPG under 2 MB, plus a PNG master. Build larger, such as 3840×2160, and downscale.
- [ ] At most 3 elements: subject, one context object, 3–5 words of text. Sometimes 0–2 words beat 3–5.
- [ ] Heavy type weight, at most 2 text colours, clean heavy stroke rather than a soft drop shadow.
- [ ] Text complements the title and never repeats it.
- [ ] Face or subject at least 25% of frame; eyes in the upper third; never crop through an eye or mouth; gaze directed toward the text or subject.
- [ ] At most 3 colours plus black and white; text-to-background contrast at least 4.5:1.
- [ ] Bottom-right duration-stamp zone, bottom-left, and far edges clear of critical text and faces.
- [ ] One emotion, one promise, one visual metaphor.
- [ ] Curiosity gap: show the consequence, withhold the answer.
- [ ] Honest: no undelivered claim, no fake official logo lockup, no fake outcome frame, no mislabelled person, no hard count the video does not confirm.
- [ ] Palette separates from platform chrome. Saturated yellow, cyan, teal, or pink fields tend to separate; white-heavy and blue-heavy fields tend to blend. Verify against the live competitor set rather than treating this as law.
- [ ] Headline cap-height roughly 13–16% of image height per line.

### 3. Render pipeline

Deterministic, in order:

1. **Base:** supplied artwork, cropped tight, hero at least 25% of frame width.
2. **Cutout and enhance only if needed:** background removal, local contrast, saturation about 1.2–1.4x, unsharp mask, background darkened or desaturated 60–80% behind the text zone.
3. **Compose:** rule-of-thirds grid, subject off-centre, negative space for type, feathered dark gradient panel behind text rather than a solid box unless the design demands it.
4. **Type with a real text renderer, never a model-rendered image of text.** White or light fill, heavy dark stroke, one accent word in a contrasting colour, size around 0.16 of image height.
5. **Export** at final size and record the recipe: source files, font, crop coordinates, colours. A thumbnail nobody can reproduce is a liability.

Use only fonts you are licensed to use in finished artwork. Some display fonts are free for finished static artwork but may not be redistributed, embedded, or bundled. Each user obtains their own copy from the foundry or authorised source. Never present a fan-made lockup as an official logo.

### 4. Shorts: two front doors

A Shorts thumbnail never appears in the Shorts feed; the feed autoplays from frame one and is won by the first 1–2 seconds. The thumbnail does appear on browse surfaces: channel grid, search, home shelves, subscriptions, playlists, notifications, shared-link previews, and TV rows.

Design two assets:

- **Custom thumbnail** for browse surfaces.
- **First frame** for the feed: strongest moment plus a one-line promise in the first second. No logo screen, no blank or dark first frame.

Check eligibility before designing: custom Shorts thumbnails may require desktop Studio, partner-program status, and phone verification, and a daily custom-thumbnail limit may exist. Verify in the actual account. If the upload field is absent, bake the designed frame into the video and select it with the frame picker, which also makes it the feed's first frame.

### 5. Shorts specifications and the central band

- Build vertical thumbnails at 2160×3840, 9:16, JPG or PNG, where the account supports custom upload. Older guides quoting smaller sizes and a 2 MB cap may be stale; check current official help.
- Never reuse a 16:9 thumbnail on a vertical video; it can be auto-replaced with an awkward crop.
- Browse placements render closer to 3:2, so a centred crop keeps only about the middle 38% of a 9:16 frame's height. Keep everything load-bearing — face and hook — in the central band, roughly y 30–70% of height. Never stack text at top and bottom. Treat the top and bottom thirds as expendable background, filled with a darkened or blurred extension of the frame, never dead black and never load-bearing content.

### 6. Shorts design rules

- [ ] 0–3 words, often none. A two-token contrast such as "99 vs 5" fits; a sentence does not.
- [ ] One subject, one face, centred, filling most of the width. Multi-face layouts that work in 16:9 turn to mush at grid size in a narrow column.
- [ ] For reaction content, a genuine reaction face is the native grammar; a character or object face is a different signal. Choose deliberately.
- [ ] Value contrast beats hue contrast: light subject and text on a dark ground, judged at stamp size on a phone grid and on TV from a distance.
- [ ] Type proportionally larger than on 16:9, one treatment, solid backing beats a thin outline at small size.
- [ ] No decimal scores or fast-moving numbers on a thumbnail. Use a stable rounded form, or no number.
- [ ] Do not borrow saturated or toxic competitor formulas. If yours would be the sixth copy of the same verdict word, it is not a gap.

### 7. Variants and testing

- Produce exactly 3 meaningfully different variants, changing one element each: hero, hook words, or background. Review the set before rendering at full cost.
- Long-form: use the platform's test-and-compare tool where available, up to 3 arms. The winner is watch-time share, not click-through alone. Run days to two weeks; log click-through at 48 hours plus retention.
- Shorts: test-and-compare may not be available. Do not plan or promise an A/B-tested Shorts thumbnail. Options are a manual before-and-after swap or batch comparison across Shorts, both confounded. Never publish the same Short twice with different thumbnails; it splits discovery signal.
- Click-through bands as a rough guide: under 2% rework packaging; 2–4% below average; 4–8% healthy; over 8% strong. Half of videos sit roughly in the 2–10% impressions range. No verified Shorts-thumbnail click-through benchmark exists; report Shorts by placement, search click-through where the thumbnail shows and viewed-versus-swiped in the feed, never one blended number.

## Outputs

- Final thumbnail file at exact dimensions, plus a master.
- For Shorts: the custom thumbnail and a verified first frame.
- A recipe note: sources, font and licence basis, crop, colours, text.
- Variant set with the one changed element named per variant.
- Test plan or an explicit statement that no valid test is available.

## Quality gates

- 320×180 test: mood, subject, and text readable.
- 120 px test in a feed mock beside 3 real competitors: distinguishable in under a second.
- Shorts central-crop test: crop the middle 3:2 region; face and hook survive intact.
- Shorts two-asset check: thumbnail and first frame both designed.
- Five-question pre-flight: one-second comprehension; emotion clear at 320×180; exactly 3 elements; text differs from title; palette separates from competitors. At least 4 of 5 to ship.
- Full-size read: every word spelled correctly, no cut-off text, no face cropped mid-feature, nothing critical in the stamp corner.
- File check: exact dimensions, sRGB, size limit met.
- Honesty check: every claim delivered by the video, every person correctly identified, every count confirmed.

## Failure modes and fixes

| Failure | Fix |
|---|---|
| Text repeats the title | Rewrite one of them; thumbnail adds the missing detail |
| Model-rendered text with spelling errors | Render type with a real text tool over the artwork |
| Three small faces in a vertical frame | One centred face; structure belongs to title and video |
| Hook stacked top and bottom on a Short | Re-compose into one lockup inside the central band |
| Designing for an upload field the account lacks | Check eligibility first; bake the frame into the video |
| Clickbait wins clicks, loses retention | Judge by watch-time share; make the promise true |
| Decimal or stale number on the image | Round to a stable form or remove it |
| Copying the dominant competitor formula | Find the gap in the top-10 scan; do not become copy six |

## Generic example

A long-form video reviews whether a game update fixed its performance. Title: "The Update Fixed the Stutter — Mostly". Thumbnail: one large reaction face on the left, a frame-rate counter reading "30" crossed against "60" on the right, two words only: "FINALLY SMOOTH?" The text extends the title instead of repeating it, the numbers are shown and verified inside the video, and the bottom-right stamp zone stays clear. At 320×180 the face, counter, and words read in under a second beside three competitor thumbnails that all use red verdict words.

The vertical cut of the same video uses a different asset: one centred face and "30 → 60" inside the central band, no other text, and a first frame that opens on the stutter itself with the promise line on screen.
