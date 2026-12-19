---
name: animate-video-graphics
description: "Animate text and graphics in short vertical videos with five locked easing tokens, anticipation-overshoot-settle builds, layer discipline, stagger caps, mask reveals, a six-transition grammar, camera language, and per-scene timing budgets at 30fps. Use when every animated short-form video, inside your reel or explainer pipeline. This skill owns how elements move. Not for live-action footage where camera movement is the motion; use cinematography rules instead."
license: MIT
---

# Motion Graphics System

By RespawnSaad

## Purpose

Animate text and graphics so every movement explains, emphasizes, or guides attention. Motion serves the story or it is removed. All numbers are 30fps; one frame equals 33.3ms. Scale proportionally for other frame rates and re-verify holds.

## When to use

- Every animated short-form video, inside your reel or explainer pipeline. This skill owns how elements move; the pipeline skill owns production around it.
- Code-rendered animation (frame-by-frame) and timeline editing alike; the tokens and budgets transfer.

## When not to use

- Live-action footage where camera movement is the motion; use cinematography rules instead.
- Decorative loops, loaders, or ambient backgrounds with no information to carry.
- To rescue a weak concept. If a scene needs a seventh transition type or a new easing curve to work, the scene concept is wrong; rebuild the scene.

## Inputs

- Storyboard with scenes, locked copy, and voiceover cue sheet: `(start_frame, end_frame, text, emphasis)`.
- Brand tokens, configurable: `[palette]`, `[fonts]`. Motion tokens below are defaults; lock yours once and reuse for series consistency.
- Music track and beat grid, if music-first timing is used.

## Principles

Taste as numbers, not adjectives: every brief states durations, stagger, and settle in frames or milliseconds. Music-first beat grids: something lands on every beat for the first 8 seconds, stillness rationed. One formal idea per film. Restraint as the flex: the banned list is the default. Text discipline: locked copy, type system with roles, overlap prevention, sound-off captions designed in.

## The easing tokens (only these; never invent a curve per scene)

Precompute each as a 101-point lookup table at script start. Reuse across the whole series: brand consistency equals token consistency.

| Token | Curve | Use | Duration |
|---|---|---|---|
| `enter` | cubic-bezier (0.16, 1, 0.3, 1), easeOutExpo | Text and graphic entrances | 9-15f (300-500ms) |
| `hero_enter` | (0.05, 0.7, 0.1, 1), emphasized decelerate | The one hero element per scene | 11-15f |
| `move` | (0.65, 0, 0.35, 1) | On-screen moves | 9-12f |
| `exit` | (0.7, 0, 0.84, 0), ease-in | Exits, always 30-50% shorter than the entrance | 6-9f |
| `pop` | easeOutBack, s=1.70158, about 10% overshoot | Badges, keywords, numbers, prices only | 9-14f |

- `ease_out_back(t, s)`: `u = t - 1; return 1 + (s + 1) * u**3 + s * u**2`. Hero word only: s=2.2, about 15% overshoot. Clamp the final frame exactly to target; no 1px jitter.
- Never overshoot a large panel or card; wobble on a big surface reads sloppy.
- Never animate scale from 0%; scale-land is 95% to 100% plus fade.
- Duration-based easing only. No per-frame physics integration; springs drift and break voiceover sync. Bake any spring feel into the lookup table.

## The build system (every hero element, in order)

1. **Anticipation:** 2-4f counter-move, 5-8% opposite direction (dip 8-12px or scale 0.95).
2. **Main action:** 8-12f on `enter` or `hero_enter`.
3. **Overshoot:** pass the rest point by 6-10px, or scale 1.03-1.08, for 2-3f, via `pop` or the phase list.
4. **Settle:** 3-6f decaying to exact rest.
5. **Hold:** at least 12-18f still before the next idea. Total hero build about 18-24f.

Implement as a phase list per element, for example `[(3, 0, -10, enter), (10, -10, +8, enter), (5, +8, 0, enter)]`, sampled per global frame. A single Back curve cannot anticipate; use phases when anticipation matters.

## Layer discipline

- **Primary or hero:** full amplitude, smoothest ease, lands first.
- **Secondary or support:** 30-50% amplitude, lag +2-3f behind primary (follow-through), 60-70% of primary duration. Every layer has its own delay and duration; never one global t.
- **Ambient:** slow sine drift only, `offset = 3 * sin(f * 0.03 + phase)` px, under 10% change, loops.
- **Simultaneity cap:** with 3 or more elements, at most one third in active motion on any frame; delay lowest-rank elements 2f to enforce.
- **Distance cap:** no element travels more than one third of the screen without an intermediate keyframe, scale, or opacity change. Long unbroken slides read as template motion.

## Stagger (lists, bullets, checklist builds)

Offset 2f per item (3f for slow premium builds, 1f for dense grids). Per item: fade plus translateY 12-20px on `enter`. Line builds overlap: the next line starts when the previous is about 70% done. Whole-group reveal capped at 18-24f; if count times stagger exceeds the cap, shrink the stagger, never extend the total.

## Reveals (prefer clipping over fading)

- **Baseline mask rise:** text rises from behind its line mask, 10-14f on `enter`, 0 rotation. In code rendering, per-frame crop is the matte: `clip_h = int(line_h * ease(t))`, pasted into a fixed clip box.
- **Mask wipe left to right:** 12-18f ease-in-out, feather the matte edge 2-4px; a hard edge looks cheap.
- **Squash and stretch:** landing squash scaleY 0.92-0.95, scaleX 1.05-1.08 with `sx * sy` near 1, recover 4-6f on `pop`. Fast travel stretches 1.05-1.12 along the motion direction at peak velocity. Numbers squash once, on the final value landing.
- **Arcs:** add a perpendicular sine bulge of 5-10% of travel distance at the path midpoint. Straight-line organic motion reads mechanical.

## Transitions (grammar of six; hard cut is the default)

1. **Hard cut, 0f.** The default: fast action, beat re-timing, viewpoint change.
2. **Cut on action:** cut at peak velocity; motion continues across the cut. Match motion direction across every cut so the eye never resets.
3. **Match cut:** hero shape at identical centre and width on both sides; slow, fast, slow; cut at the fastest point. Just cut, no transition frames.
4. **Dissolve, 12-24f, rare:** time passing or location change only.
5. **Infinite zoom:** scale 1.0 to 3.0 or more over 20-30f through a sub-frame such as a window, screen, or logo shape; never stop zooming between scenes.
6. **Morph, 15-24f:** same-fill shapes only; interpolate polygon vertices with equal vertex counts; text-to-shape is about an 8f cross-dissolve while scaling.

Whip pan: 6-10f blur plus horizontal stretch, direction matched both sides, 3f either side of the cut. **Cut test, mandatory:** if a transition cannot answer "what does this shot give me the last one didn't?", hard cut on the beat or motion peak instead.

## Camera language

Every storyboard beat names one camera move, never "zoom in a bit". Core mappings: hook equals impact zoom or fast push (`pop`); lock-in equals slow push, scale 1.00 to 1.06 (`move`); transition equals whip pan or tilt with directional blur; payoff reveal equals dolly out or cinematic pullback; emphasis equals dolly in (`hero_enter`); idea shift equals rack-focus blur ramp; depth equals parallax multi-layer move; CTA equals pull back, then hold. Banned as decoration: camera shake, dramatic shake, filler spins, true-3D orbits faked in 2D. One beat, one move, one idea; moves land on the beat, starting about 0.05s early.

## Timing budgets (per scene, non-negotiable)

Scene frame budget equals build (12-18f) plus HOLD (at least word_count times 15f) plus exit (6-9f). Frames running short? Steal from build or exit, never from hold. Reading floor: an information-bearing word gets at least 9f on screen. On-screen informational text runs at 60-90 words per minute even when voiceover runs at 150; show phrases, not every spoken word. The final phrase holds a full beat longer than any other hold.

## Outputs

- Animated scenes built from locked tokens, phase lists, and cue-sheet timing.
- A storyboard naming one camera move and one transition per beat, each passing the cut test.
- Verification frames at anticipation, peak overshoot, settle, and mid-stagger.

## Quality gates

- [ ] Only the five tokens used; no ad-hoc curves.
- [ ] One focal element animates first; entrance order equals reading order.
- [ ] Hook and emphasis words animated; everything else calm. If every word does a backflip, nothing stands out.
- [ ] Exits leave in the direction motion was heading, never reversed, never the entrance ease played backwards.
- [ ] Text timing from the cue sheet, never hardcoded inside draw code.
- [ ] Simultaneity at most one third on sampled frames; group reveals within 24f.
- [ ] Every scene hold at least word_count times 15f, verified from the cue sheet.
- [ ] Motion that draws attention to itself instead of the idea is rejected and simplified.

## Failure modes & fixes

- **Everything stops on the same frame:** add follow-through lags, +2-3f per layer.
- **Group reveal overruns:** shrink stagger, cap at 24f.
- **Wobble on panels:** `pop` was applied to a large surface; switch to `enter` at 95% to 100%.
- **Motion feels templated:** check distance cap, simultaneity cap, and whether tokens were replaced with ad-hoc curves.
- **Voiceover desync:** timing was hardcoded; move it to the cue sheet.

## Generic example

Checklist scene, four items: hero title mask-rises over 12f on `hero_enter`, holds. Items stagger in at 2f offsets, each fading and rising 16px on `enter`, group complete inside 24f. The final number pops once with squash on landing. Exit is a hard cut on the beat into the payoff scene, camera pulling back to reveal the full checklist. Hold time computed from word count before rendering, not judged by eye after.
