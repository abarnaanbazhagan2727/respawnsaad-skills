---
name: maintain-character-consistency
description: "Build and maintain character sheets and a series bible so AI-generated illustrated/webtoon panels keep the same faces, outfits, locations, and visual identity across episodes. Use before generating any serialized illustrated story. Use when starting any serialized illustrated story, webtoon, comic, or recurring-character visual series for [your channel]/[your brand]. Not for one-off illustration with no recurring characters; a simple style note suffices."
license: MIT
---

# Character Consistency Bible

By RespawnSaad

## Purpose

AI image models drift: faces morph, hairstyles change, outfits swap colours, and locations rearrange themselves between panels. This skill creates a frozen, versioned reference pack — character sheets, wardrobe, locations, style lock, and negative rules — plus a continuity log, so every panel is generated against the bible (not against the previous panel) and checked against it before lettering or editing.

## When to use / not use

**Use when:**
- Starting any serialized illustrated story, webtoon, comic, or recurring-character visual series for [your channel]/[your brand].
- A character's face/outfit has started drifting between episodes and needs locking down.
- Handing generation to another person/model and needing identical results.

**Do not use when:**
- One-off illustration with no recurring characters; a simple style note suffices.
- The "reference" would be a real person's likeness without consent — never build a bible around an identifiable real person you do not have rights to depict.
- Copying another creator's character design or identity; build original characters, learn principles only.

## Inputs required

- Story premise, genre, tone, and episode format (panel count, aspect ratio).
- Cast list: lead and supporting characters with roles.
- Art direction: medium (e.g. painterly, clean line, semi-realistic), lighting, palette, camera language.
- Image generation tool/model you will use, and whether it accepts reference images — verify capability before designing around it.
- Any wardrobe/location requirements from the story (workplace, home, signature items).

## Step-by-step workflow

1. **Write the lead character spec.** Name, age range (adult where romance/sexualised roles are involved), face shape, skin tone, hairstyle and colour, eye colour, build, signature outfit colours, one recognisable accessory, profession, personality, moral code. Specific beats pretty: "chin-length black bob, left-side parting, small mole below right eye" locks better than "beautiful woman".
2. **Design supporting cast for contrast.** Distinct silhouettes, hairstyles, heights, and colour palettes per character so readers (and the model) never confuse them. No two characters share hair + palette.
3. **Define recurring locations.** For each: fixed visual details (wall colour, window position, key props, lighting direction) written as a reusable prompt block. Locations drift as badly as faces.
4. **Set the style lock.** Medium, line quality, lighting, colour palette, camera language, and rendering finish — written once, pasted into every generation prompt verbatim.
5. **Write negative rules.** No face drift, no outfit changes unless the story requires it, no extra fingers/limbs, no text or watermark in panels (letter separately), no real-person likeness, no extra people beyond the brief.
6. **Generate the reference pack.** For the lead: front face, three-quarter left, three-quarter right, profile, full body, six expressions (neutral, joy, fear, anger, grief, shock), wardrobe set, and location plates. Supporting cast: front, three-quarter, full body, key expressions minimum.
7. **Approve and freeze.** Review the pack at 200% zoom for anatomy (hands, eyes, ears), consistency across views, and age/appearance match to spec. Fix or regenerate failures now — a flawed reference multiplies into every panel. Save as a versioned pack (e.g. `bible-v1`) and never silently overwrite it.
8. **Generate panels against the pack.** Every panel prompt references the frozen pack images + style lock + negative rules — never the previous panel as the identity source (that compounds drift).
9. **Run the continuity gate.** Compare each panel to the sheet: face, hairstyle, outfit colours, age, body type, location details, props. Critical continuity must pass 10/10 before lettering; regenerate or targeted-edit any drift.
10. **Maintain the continuity log.** After every episode record: injuries, props (phone, bag, documents) and who holds them, wardrobe changes, time of day, location, and who knows which secret. The next episode's prompts start from the log.
11. **Version changes deliberately.** If a character's look must evolve (haircut, injury scar), create `bible-v2` with the change documented and the story reason; keep v1 for flashbacks.

## Outputs

- Series bible document: character specs, cast contrast table, locations, style lock, negative rules.
- Frozen, versioned reference pack (character sheets, expressions, wardrobe, location plates).
- Continuity log template, updated per episode.
- Panel check record showing continuity gate results.

## Quality gates checklist

- [ ] Lead pack complete: front, three-quarter L/R, profile, full body, six expressions, wardrobe, locations, style lock.
- [ ] Supporting cast visually distinct in silhouette and palette.
- [ ] Reference pack inspected at 200% (hands/eyes/anatomy) and frozen with a version name.
- [ ] Every panel generated from the pack, not from the previous panel.
- [ ] Continuity gate 10/10 on critical items before lettering/editing.
- [ ] No text/watermark/extra people in panels; no real-person likeness.
- [ ] Continuity log updated after each episode (props, injuries, secrets, time, place).

## Failure modes & fixes

- **Face drift:** each episode's lead looks like a cousin of the last. Fix: stronger reference weighting, regenerate with pack references, simplify distinguishing features to ones the model holds reliably.
- **Outfit colour swaps:** signature colours change per panel. Fix: state colours in every prompt, include wardrobe plate as reference, check at the gate.
- **Location rearrangement:** windows/doors migrate. Fix: location plate reference + fixed-details prompt block; crop/reframe if a panel is otherwise perfect.
- **Anatomy failures:** extra fingers, merged hands, asymmetric eyes. Fix: targeted edit, regenerate (set a retry limit, then rewrite the beat/framing to avoid the hard pose).
- **Reference creep:** quietly swapping in a "better" sheet mid-series. Fix: version deliberately; audience notices identity changes.
- **Age drift:** character reads younger/older across panels, a policy and story problem. Fix: age range in spec and prompt; reject panels that read outside it.

## Generic example

[Your channel] launches a suspense webtoon. Lead spec: "Mira, 28, oval face, warm brown skin, chin-length black bob with left parting, dark brown eyes, rust-red coat as signature colour, silver stud earring, archivist." Pack generated and frozen as `bible-v1`; her brother is taller, curly hair, teal palette — never confusable. Episode 1 panels are each generated with pack references; one panel drifts (hair lengthens, coat turns maroon) and is regenerated before lettering. Continuity log after episode 1: "Mira holds the brass key; coat torn at left cuff; night; brother does not yet know about the letter."
