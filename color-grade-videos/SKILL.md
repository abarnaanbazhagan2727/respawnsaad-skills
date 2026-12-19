---
name: color-grade-videos
description: "Grade graphics reels identically with one locked ffmpeg chain (deband, grain, master S-curve with highlight shoulder, saturation control), freeze it into a versioned Hald LUT, deliver Rec.709 limited range, and pass a numeric signalstats QC gate on every file. Use when final encode of every graphics-led vertical reel in a series. Not for photographic or face-camera footage as the main content; use the face exception only for inserts."
license: MIT
---

# Color Grading System (ffmpeg-only)

By RespawnSaad

## Purpose

Grade every graphics reel identically, from one locked chain, verified numerically, so a dark editorial palette survives platform compression rich instead of washed out. Default palette anchors, configurable to your brand: obsidian `#0A0A0C` (luma about 10 full range, about 25 limited), soft white `#F5F2EA` (about 243 / 225), accent yellow `#FFC933` (red channel at the 255 ceiling; luma about 202 / 189). If your palette differs, re-derive the anchors and the accent rule below for your most saturated colour.

## When to use

- Final encode of every graphics-led vertical reel in a series.
- Any code-rendered or animate-video-graphics video where frames are palette-exact and consistency across episodes matters.

## When not to use

- Photographic or face-camera footage as the main content; use the face exception only for inserts, and a proper colour workflow for full photographic pieces.
- HDR delivery; this chain targets 8-bit SDR Rec.709.
- Fixing a bad render. Clipping baked in at render cannot be recovered by any grade; re-render instead.

## Inputs

- A lossless assembled master (see architecture below).
- Your palette anchors and which colour sits at a channel ceiling: `[accent colour]`.
- ffmpeg with libx264, and ffprobe for QC.
- A reference QC row from the first approved file, once established.

## The architecture (never deviate)

1. **Render clean.** Palette-exact frames, ungraded. Grain goes only into background layers at render; text layers stay clean.
2. **Assemble losslessly.** `libx264 -crf 0` (or ffv1 for archive). Never grade a lossy intermediate.
3. **Grade once, at final encode**, with the master chain: one transform, identical on every frame.
4. **Verify numerically** with the QC gate, and file the probe output next to the encode command.

Photographic inserts that need correction are pre-graded on the asset alone before assembly, never by unlocking the master chain. A look change means a new LUT version from the next episode, never retro-applied mid-series.

## The master chain (series default)

```bash
ffmpeg -i assembled_lossless.mp4 \
 -vf "deband=1thr=0.02:2thr=0.02:3thr=0.02:4thr=0.02:range=16:blur=1,noise=alls=5:allf=t+u,curves=master='0/0 0.25/0.21 0.5/0.50 0.75/0.79 0.9/0.87 1/0.94':interp=pchip,eq=saturation=1.00,format=yuv420p" \
 -c:v libx264 -profile:v high -crf 16 -preset slow \
 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
 -movflags +faststart out_1080x1920.mp4
```

Why each stage exists:

- **deband** at low thresholds only; high values eat thin text strokes. It replaces banded pixels before the encoder sees them.
- **noise alls=5, allf=t+u:** just enough grain that H.264 cannot collapse the near-black ground into macro-block blotches, the real cause of "washed out". It exists for the encoder, not the viewer, and must be invisible at phone size. Never use `gradfun` before lossy compression; its dither is playback-only and compression removes it, so bands return.
- **curves (master, pchip):** the S-curve. Midtone contrast from the middle slope; `interp=pchip` because the default spline can overshoot and clip. The 0.9/0.87 to 1/0.94 shoulder caps whites near 94% so soft white never hard-clips into a flat block after re-encode. Master curve only; per-channel S-curves shift hue in saturated areas.
- **eq saturation=1.00:** the palette is already final; saturation is a correction here, not a look. Working band 0.92-1.05, default 1.00. Saturation sits before the final shoulder logic; the shoulder is the last thing touching channel ceilings.

## Hard rules

- **Blacks stay anchored for graphics.** `0/0`, never lift the dark ground globally. A lifted variant is for photographic looks only. Washed-out blacks are fixed by grain and range tags, never by lifting.
- **Range integrity:** limited range in the tag and in reality. YMIN near 25 on a limited encode. A full-range file tagged tv (crush) or limited content tagged pc (wash) is a fail; re-encode.
- **The ceiling accent is never boosted.** With red already at 255, any saturation increase clips red while green and blue move, so hue slides and flat fills posterize. If the accent still clips after the chain, the approved fallback is a per-channel endpoint pull, `curves=r='0/0 1/0.97':g='0/0 1/0.95':b='0/0 1/1'`, which redefines the delivered accent and needs one-time human approval before becoming the series standard.
- **Vibrance discipline:** pure-graphic reels keep vibrance at 0. Mixed or photo reels may use intensity 0.10-0.30. Before relying on it, run a palette-strip test: crop accent and muted swatches, compare signalstats before and after; the accent's SATAVG must move less than the muted swatch's, otherwise vibrance buys nothing. Never `alternate=1`; it changes hues.
- **Text edges are built in luma, not hue.** Delivery is 4:2:0, so chroma is quarter-resolution and colour-only edges smear at any bitrate. Soft white on obsidian (luma difference about 233) and yellow on obsidian (about 192) are safe luma edges. Yellow on soft white (about 41) is forbidden for small text; re-render, never re-grade. Accent-coloured text strokes at least 3-4px at 1080 wide. Luma-only sharpening, `unsharp=5:5:0.3:5:5:0.0`, is the only sanctioned encode-side mitigation; skip it if it halos.

## The LUT (series lock)

Once the chain is approved on a test reel, freeze it into a Hald CLUT and grade future reels with that single file:

```bash
# Build once:
ffmpeg -f lavfi -i haldclutsrc=8 -vf "curves=master='0/0 0.25/0.21 0.5/0.50 0.75/0.79 1/0.94',eq=saturation=1.00" -frames:v 1 grade_hald_v1.png
# Apply (lossless intermediates only):
ffmpeg -i in.mp4 -i grade_hald_v1.png -filter_complex "[0][1]haldclut=interp=tetrahedral" -c:v libx264 out.mp4
```

Name and date every LUT version; never edit one in place. LUTs are dumb maps with no scene adaptation and bake in any clipping, which is why the chain is approved before freezing. Validate each new LUT on a palette chart: graded swatches must match the direct chain within plus or minus 1 code value, else regenerate at a larger Hald level. There is no LUT intensity slider; fading a LUT means deliberately blending graded and ungraded streams, never improvised per reel.

## Delivery target

Rec.709, 8-bit SDR, H.264, yuv420p, color_range tv, all four colour tags present. Every platform re-encodes, so one correct master defends all of them. An oversize upload master is a signal-grade tactic to verify per platform, never a guaranteed quality promise.

## Face exception (face-camera inserts only)

Graphics reels have no skin: add no skin step, and never dull the accent to solve a problem the reel does not have. For face inserts, ffmpeg has no skin qualifier, so the defence is order and restraint: white-balance first with small `colorbalance` moves (plus or minus 0.05), saturation last and at most 1.05, prefer vibrance over saturation. QC with `histogram=mode=color2`: the skin cluster's angle must not move between balanced and final frames; only its distance from centre may change.

## Quality gates — numeric QC gate (every delivery file, no eyeballing)

```bash
ffprobe -show_streams out.mp4
# must show bt709 / bt709 / bt709 / color_range=tv; any "unknown" is a FAIL
ffprobe -f lavfi "movie=out.mp4,signalstats" -show_entries frame_tags=lavfi.signalstats.YMIN,lavfi.signalstats.YMAX,lavfi.signalstats.YAVG,lavfi.signalstats.SATAVG,lavfi.signalstats.SATMAX -of compact
ffmpeg -i out.mp4 -vf "signalstats=out=brng:color=red" -f null -
# out-of-range overlay population must be zero or fully explained
```

Pass criteria, with the reference row set once from the first approved reel and then held:

- YMIN near 25 (limited encode) and identical across the series.
- YMAX at or below roughly 240 full-range equivalent, the shoulder cap; never a hard 255 plateau from the white.
- YHIGH measurably below YMAX; a gap means the shoulder exists, equality means a clipped plateau and a fail.
- SATMAX stable reel to reel within a small tolerance; a jump means a saturation or LUT fault.
- Accent flat-fill crop is a single tight signalstats cluster; two populations mean posterization and a fail.
- Determinism: the same test reel through the chain on two builds gives bit-identical YAVG, SATAVG, YMIN, YMAX.

## Outputs

- Graded delivery file with correct tags and faststart.
- Probe and signalstats output filed beside the encode command.
- Versioned LUT file, once frozen, with its validation record.

## Failure modes & fixes

- **Washed-out blacks after upload:** check range tags first (tagging, not grading), then grain presence.
- **Banding in gradients:** deband thresholds or noise too low. Verify on the encoded file on a non-OLED screen, never the master.
- **Accent gone green or pale:** a saturation stage ran after or inside the chain. Remove it; the accent is never boosted.
- **Haloed text:** remove the unsharp stage.
- **QC gate fails twice on the same file:** stop and escalate. The input render is wrong; re-render, do not re-grade.

## Generic example

A 30-second checklist reel renders clean at 1080x1920, assembles losslessly, and grades through the master chain at crf 16. QC shows YMIN 25, YMAX below the shoulder cap, YHIGH below YMAX, SATMAX matching the reference row, and a single-cluster accent crop. The file ships; the probe output is filed with the project so the next episode compares against the same numbers.

## Deterministic helper

Run `scripts/qc_check.py` for the numeric/format check named in its docstring. It is stdlib-only, read-only (except reading the file you name), and fails closed with reasons. A helper PASS never replaces the quality gates above.
