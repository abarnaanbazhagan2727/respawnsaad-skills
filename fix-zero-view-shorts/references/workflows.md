# Shorts Zero Views Fix — detailed reference

By RespawnSaad. Read this when executing the detailed steps; the core workflow and quality gates stay in `../SKILL.md`.

## Workflows

### Per-video diagnosis (public Short at 0 after 24 hours)

1. Public? If scheduled, private, or unlisted, wait; it is not a failure.
2. In the Shorts tab? A redirect means it is not a Short.
3. Restrictions: any claim or flag? 1–3 minutes plus a claim means blocked.
4. Audience setting correct?
5. Shown in feed, chose-to-view, traffic sources?
6. Shown in feed near 0 and steps 1–5 pass: reused-content reach cut or topic and competition. Fix the format, not the upload.
7. Shown in feed healthy, chose-to-view low: opening problem. Fix the next Short.
8. Log the verdict per video. Never diagnose from memory.

### Pre-upload checklist

- [ ] Vertical or square, 3 minutes or under; if over 60 seconds, audio is claim-free or the block risk is accepted knowingly.
- [ ] Visibility plan clear; judge views only after it goes public.
- [ ] Audience setting honest.
- [ ] Originality gate: your voice or commentary is the point, with a storyline. A bare moment clip goes out knowingly as a low-reach format, flagged.
- [ ] No bought engagement, no sub-for-sub, no misleading packaging, no re-upload of a deleted flop.
- [ ] Description accurate, credited, and free of keyword walls.

### Weekly re-check

- Re-read Shown in feed and views for public Shorts older than 7 days; note late spikes.
- Audit the mix: what share of the last 10 Shorts carry original commentary versus bare clips? A bare-clip majority means the channel still fits the deprioritised profile.
- Re-check restrictions on every public Short; claims can land late.

## Worked example: realistic public Short with zero views

**Data status:** The scenario and all metrics below are **illustrative/sample
data**, not real YouTube Analytics or real-world evidence. No live YouTube
video was tested and no actual creator outcome is claimed.

### Example scenario and input details

A creator says: "My 42-second public Short was published 48 hours ago and has
0 views in Studio." The following is a realistic but invented support case:

| Input | Illustrative value |
|---|---|
| Video link/ID | `ILLUSTRATIVE-SHORT-001` (not a real video) |
| Publish time | 48 hours before diagnosis |
| Duration/aspect ratio | 42 seconds / vertical |
| Public counter | 0 views in the scenario |
| Studio visibility | Public |
| Restrictions/claims | None reported |
| Audience setting | Not made for kids |
| Processing/status | Complete / HD available |
| Studio **Shown in feed** | 3 |
| Studio **chose-to-view** | Not meaningful at this sample volume |
| Traffic sources | Almost entirely channel page |
| Format | A borrowed moment clip with subtitles and an on-screen hook, no voice, commentary, or storyline |
| Recent channel mix | 8 bare clips and 2 Shorts with original commentary in the last 10 uploads |

The creator's honest description is that the clip does not add a point of view;
the subtitles and hook only identify or package the borrowed moment.

### Initial observations

- The counter and Studio both indicate little to no distribution in this
  sample. `Shown in feed: 3` is the more useful feed-distribution signal.
- This is a likely distribution problem rather than a retention diagnosis:
  a true zero should be separated from a weak hook by checking feed
  impressions first.
- `Shown in feed` being only 3 does not itself prove that reused content is
  the cause. It narrows the investigation and must be combined with format,
  channel-mix, and restriction checks.

### Step-by-step diagnosis path

1. Confirm the video is public and past scheduling/private/unlisted scope.
2. Confirm the video is recognized as a Short and opens in the Shorts player.
3. Check restrictions and claims in Studio.
4. Check processing and audience settings.
5. Compare public views with Studio Analytics and Realtime.
6. Read `Shown in feed`, chose-to-view, and traffic sources.
7. Audit originality and the channel mix.
8. Re-check topic/competition only after format and distribution gates.
9. Record the best-supported verdict and a format fix; do not delete or
   re-upload the sample Short.

### All relevant diagnostic gates checked

| Ladder gate | Illustrative finding | Result |
|---|---|---|
| 1. Not actually a Short | Vertical and 42 seconds | Pass: format qualifies |
| 2. 1–3 minute Short with active copyright claim | No claims reported; under 60 seconds | Pass/no applicable claimed block reported |
| 3. Reused or repetitive content | Borrowed moment with subtitles/hook only; no voice, commentary, or storyline | Strong fit |
| 4. Visibility | Public | Pass |
| 5. Processing/checks | Complete; HD available | Pass |
| 6. Made for kids | Not made for kids | Pass |
| 7. Guidelines, age restriction, removal, or strike | None reported | Pass |
| 8. Topic mismatch/competition | Possible but cannot be separated from the stronger format gate on this data | Inconclusive |
| 9. Metric verification lag | Public and Studio counts are both near zero in the sample | Not indicated; verify Realtime/Analytics again later |
| 10. Title/thumbnail | Not a cause of a true feed zero; Shorts autoplay | Not the primary diagnosis |

Additional checks:

- Channel-page traffic is dominant, so the feed is not meaningfully testing
  the video in this sample.
- Channel mix is 2/10 original-commentary Shorts and 8/10 bare clips (20%
  versus 80%), consistent with a channel-level aggregation profile.

### Evidence and findings

- **FACT (skill's documented platform guidance):** A public Short at a true
  zero after about 24 hours should be checked from Studio; `Shown in feed`
  is the first diagnostic.
- **INPUT (illustrative):** The invented Studio value is `Shown in feed: 3`;
  this is sample input, not observed real analytics.
- **INFERENCE (illustrative):** The near-zero feed signal and channel-page
  traffic fit a distribution problem rather than a retention/hook diagnosis.
- **FACT (skill's documented policy interpretation):** Subtitles, crops,
  layouts, and minor packaging edits do not by themselves make borrowed
  footage significantly original.
- **INFERENCE (illustrative):** Gate 3 is the best-supported fit; gate 8
  remains possible and cannot be proven without broader topic and
  competition data.
- **SPECULATION (rejected):** No conclusion is drawn from phone verification,
  a new-account limit, a fixed 24–48-hour push timetable, or a seed-audience
  size. Those explanations are folklore in this skill and are not supported
  by the supplied information.

### Final diagnosis

The best-supported illustrative verdict is **gate 3:
reused/repetitive-content reach is the leading cause**, with topic or
competition (gate 8) unresolved. This is not proof that YouTube applied a
specific enforcement or distribution action: on real data, Studio, restrictions,
and an originality audit would be reviewed before making that determination.
This sample does not support blaming the hook for a true near-zero
distribution count.

### Recommended corrective actions

- Leave the stalled sample Short up; do not delete and re-upload it.
- Make original commentary/voice the point of the next Shorts.
- Use borrowed segments as short evidence rather than the whole experience,
  and keep permission/credit for copyright safety without treating them as
  distribution protection.
- Give each next Short one storyline or thesis.
- Mix in fully original Shorts and work toward less than a bare-clip majority
  in the channel.
- Apply the pre-upload originality checklist before publishing.
- Do not buy views or engagement, use sub-for-sub, or self-watch on multiple
  devices.
- Judge outcomes over days and weeks rather than 24 hours.

### Expected follow-up checks

For a real video, re-check Studio after the normal analytics update and later
at 7 and 30 days:

- `Shown in feed`: whether feed impressions increase for new, similarly
  formatted Shorts.
- Chose-to-view and view duration: whether the opening and retention improve
  on Shorts that receive enough feed impressions.
- Traffic sources: whether discovery moves beyond the channel page.
- Restrictions: whether claims or flags appear or change.
- Channel mix: whether more of the recent uploads add original commentary or
  fully original value.

Record results by date and keep the same metrics and Studio scope so later
comparisons are meaningful.

The illustrative example shows that a format fix may improve future
distribution; it does not guarantee recovery or a view target.
