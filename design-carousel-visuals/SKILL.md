---
name: design-carousel-visuals
description: "Design premium mobile-first carousels, thumbnails, prompt cards, and pins with real interfaces, readable type, clear hierarchy, per-post themes inside a configurable brand palette, exact platform dimensions, and a visual quality gate. Use when every carousel, thumbnail brief, prompt card, and pin visual. Not for logos and brand identity design; those need a dedicated identity process."
license: MIT
---

# Carousel, Thumbnail & Visual Design

By RespawnSaad

## Purpose

Design premium, mobile-first visuals in a consistent editorial system: real interfaces, readable type, clear hierarchy, and a distinct theme per post inside your brand palette. This skill writes briefs and design specs; image generation, if used, happens in whatever tool you choose, under the same gate.

## When to use

- Every carousel, thumbnail brief, prompt card, and pin visual.
- Visual briefs for an image-generation step.
- Refreshing a series identity without making every post look identical.

## When not to use

- Logos and brand identity design; those need a dedicated identity process.
- Photographic shoots or video editing, beyond cover and thumbnail frames.
- Any visual whose claims you cannot verify. Design never launders an unverified claim.

## Inputs

- The post's hook and copy, locked before design starts: `[headline]`, `[supporting copy]`.
- Brand tokens, configurable: `[palette]`, `[display font]`, `[body font]`. A proven dark editorial default: near-black `#0A0A0C`, warm yellow `#FFC933`, cream `#F5F2EA`, restrained grey. Substitute your own palette; keep the contrast and hierarchy discipline.
- Proof element: a real interface screenshot, chart, or before/after you have rights to use.
- Target platform and dimensions (table below).
- Series identity elements, if any: `[badge system]`, `[recurring frame]`.

## Core rules

- **Never big text plus empty background plus button.** The formula is HOOK + VISUAL STORY + INFORMATION + PROOF + HIERARCHY + BRAND. A visual missing most of those is a placeholder, not a design.
- **Real product interfaces only.** No fake app screenshots, no generic robot stock art, no random neon effects, no unreadable tiny text, no decorative motion without meaning.
- **Per-post theme varies within the palette.** Same colour family, different layout, accent balance, imagery, and composition per post. Never two near-identical posts in one day.
- **Series identity is a frame, not a day theme.** A badge system may repeat; layout and imagery still vary per post.
- **Contrast at least 4.5:1 for text.** Respect platform safe zones. Alt text for every meaningful image.
- **Ranking or Top-N cards carry:** ranking badge, name, "best for", key benefit, limitation, and an access or link cue. A card with benefits but no limitation is an ad, not a review.
- **Prompt cards** show the prompt in a readable code-style block or clean card; the prompt is never shrunk to fit beside other content. Give it its own slide.
- **Thumbnails must match the content.** A deceptive thumbnail is a critical failure, however well it converts.
- **Pre-post full text scan:** before scheduling or publishing, read every word on every image against the brief, one by one. Any typo, wrong word, duplicated word, or cut-off text means fix and re-export before the post goes out.

## Dimensions (defaults, verify against current platform guidance)

| Format | Size | Notes |
|---|---|---|
| Instagram carousel | 1080x1350 | 7-10 slides; slide 2 is a second hook, not a contents page |
| Pinterest pin | 1000x1500 | Exact 2:3; convert before upload, pad rather than crop so text survives |
| Vertical short cover | 1080x1920 | Keep text inside safe zones |
| Square post | 1080x1080 | Resize from the master, check type still reads |
| LinkedIn document carousel | PDF, 1080x1350 pages | Document format first where supported |
| Video thumbnail | 1280x720 | Promise must match content; readable at small size |

Generated images rarely land on exact dimensions; resize to the exact target before scheduling. A sub-1% squeeze is invisible; a wrong ratio triggers platform warnings and cropping.

## Step-by-step

1. **Name the theme.** One unique theme name per post, recorded in the brief, so repeats are visible in your log.
2. **Sketch the layout.** Slide by slide for carousels: hook slide, second hook, one idea per slide, proof slide, recap, CTA. For thumbnails, sketch 3 concepts, choose one against the promise-match test.
3. **Set palette balance.** Decide which colour leads this post and where the accent lands; vary it from the previous post.
4. **Write the headline for the visual:** 3-8 words, hook readable at a glance and at thumbnail size.
5. **Place the proof element.** Real UI, screenshot, chart, or annotated example. If no verified proof exists, redesign around information you can prove; never fake a screenshot.
6. **Check text density.** If a slide needs squinting on a phone, split it. Minimum readable sizes beat completeness per slide.
7. **Apply type scale and spacing tokens** consistently for the format; lock them once per series and reuse.
8. **Write alt text** describing the meaningful content, including headline text.
9. **Export at exact dimensions**, then run the visual gate and the full text scan on the exported files, not the design canvas.
10. **Log one gate line per visual** in its copy file, for example `VISUAL-GATE: PASS [date] [theme]`, so scheduling never relies on memory.

## Visual brief format (every brief carries all fields)

Theme name (unique per post) · layout sketch (slide by slide for carousels) · palette balance · headline text (3-8 words) · proof element · text density check · dimensions · alt text.

## Outputs

- Exported visuals at exact platform dimensions.
- A completed brief per visual, with theme name and alt text.
- A gate record line per visual in the copy file.

## Quality gates (one FAIL means revise, never ship)

- [ ] Hook reads at a glance and at thumbnail size.
- [ ] Formula present: hook, visual story, information, proof, hierarchy, brand.
- [ ] Proof element is real and rights-cleared; no fake interfaces.
- [ ] Contrast at least 4.5:1; safe zones respected.
- [ ] Theme distinct from the previous post; series frame intact if applicable.
- [ ] Exact dimensions for the platform; pin at exact 2:3.
- [ ] Full text scan passed on exported files, word by word against the brief.
- [ ] Alt text written for every meaningful image.
- [ ] Thumbnail promise matches the content it opens.

## Failure modes & fixes

- **Two posts look identical.** Change layout, accent balance, and imagery, not just the headline. Log theme names to catch repeats early.
- **Text cut off after upload.** The ratio was wrong or safe zones were ignored. Re-export at exact dimensions; pad, never crop, when converting ratios.
- **Tiny prompt text.** Give the prompt its own slide at readable size; completeness moves to the caption.
- **Generated image has garbled words.** Regenerate or typeset the text yourself over a clean background. Never ship a visual with a known text defect.
- **Pretty but empty.** Add information and proof, or kill the visual and let strong copy carry the post.

## Generic example

Carousel: "5 free tools for [task], ranked." Theme name: "ledger". Slide 1 hook with the ranking badge frame; slide 2 second hook naming the judging criteria; slides 3-7 one tool each with badge, best-for, benefit, limitation, and a real interface crop; slide 8 recap table; slide 9 save-and-share CTA. Palette leads with cream this time because the previous post led with near-black. Brief, alt text, and gate line are filed with the copy before scheduling.
