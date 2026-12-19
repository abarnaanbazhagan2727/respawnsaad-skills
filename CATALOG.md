# RespawnSaad Skills — Catalog

By RespawnSaad. MIT licensed. Universal agent skills (SKILL.md) for Claude Code, Codex, Cursor, Gemini CLI, Copilot and any agent supporting the Agent Skills format.

## How people list skills on GitHub (research summary, 18 Dec 2026)

- One repo per family, `skills/<name>/SKILL.md` or `<name>/SKILL.md` folders, auto-discovered by `npx skills add <owner>/<repo> --skill <name>`.
- Repo About description = what it does + for which agents (searched by GitHub). Up to 20 topics, lowercase-hyphen: always `agent-skills`, `claude-code-skill`, `codex-skill`, plus domain topics.
- README opens with one paragraph, install line, real example prompt, what it touches, license, how to remove. Frontmatter `description` is the trigger: concrete use-when wording.
- LICENSE file GitHub recognizes (MIT), semantic version + CHANGELOG, social preview 1280x640, pinned flagship repo on profile, submit to awesome lists only after reading their rules.
- Competitor reality: SEO/blog/prompt/thumbnail/ffmpeg skills already exist in large collections; webtoon/comic skills exist but mostly as full apps/pipelines, not lightweight suspense-webtoon craft skills. Our edge = quality gates, failure modes, honest/no-fake-proof rules, numeric QC, and complete operator systems in one file.

## Audit status
Internal Tier S/A/B ranking only — not an audit grade. See AUDIT-REPORT-2026-12-18.md for auditor scores and evidence limits.

## Ranking method

S = most premium / unique / SaaS-like, rarely uploaded as a standalone skill. A = strong premium, exists elsewhere but ours adds gates/QA/honesty system. B = solid universal utility, common category, premium execution.

## Repository metadata (ready to paste on GitHub)

- **Repo name:** `respawnsaad-skills`
- **About description:** Premium open-source Agent Skills by RespawnSaad — webtoon, short-video, YouTube, SEO and creator workflows with quality gates. For Claude Code, Codex, Cursor, Gemini CLI.
- **Topics (20):** agent-skills, claude-code-skill, codex-skill, ai-agents, skills, webtoon, comic, youtube-shorts, video-editing, design-youtube-thumbnails, seo, content-creation, creator-tools, prompt-engineering, social-media, automation, open-source, mit-license, respawnsaad, ai-workflows
- **License:** MIT. **Version:** v1.0.0. **Social preview:** 1280x640 PNG, RespawnSaad + '54 Premium Agent Skills'.

## Install (after publish)

```bash
npx skills add respawnsaad/respawnsaad-skills --skill <skill-name>
# or copy any skill folder into your agent skills directory
```

---

## 1. create-animated-reels — Tier S

- **Description:** Produce a premium 30-second vertical animated reel (1080x1920) frame by frame, where every effect must explain, emphasize, transition, reset, emote, prove, or clarify, with storyboard, sound design, technical QC, and a pre-publish QA gate. Use when A short vertical video needs designed motion rather than raw footage: explainers, step-by-step tutorials, before/after reveals, checklist builds. Not for talking-head or live-action content where a camera recording is the honest format.
- **Category:** video | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 98 lines
- **Tags/topics:** agent-skills, video, create-animated-reels, animated, reel
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill create-animated-reels`
- **Example prompt:** "Use create-animated-reels for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [create-animated-reels/SKILL.md](create-animated-reels/SKILL.md)

## 2. produce-webtoon-series — Tier S

- **Description:** Autonomous end-to-end operator for premium serialized suspense webtoon short videos — research, story, character bible, panels, lettering, edit, sound, QC, publishing package, and analytics — with the human handling only login, payment, policy-sensitive decisions, and publish approval where the platform requires it. Use when running a recurring serialized illustrated-story series on [your channel] with a defined format and quality bar. Not for the story, characters, or style would copy another creator's heroine, stories, music, or identity — original work only.
- **Category:** webtoon | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 86 lines
- **Tags/topics:** agent-skills, webtoon, produce-webtoon-series, autonomous, webtoon, operator
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill produce-webtoon-series`
- **Example prompt:** "Use produce-webtoon-series for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [produce-webtoon-series/SKILL.md](produce-webtoon-series/SKILL.md)

## 3. maintain-character-consistency — Tier S

- **Description:** Build and maintain character sheets and a series bible so AI-generated illustrated/webtoon panels keep the same faces, outfits, locations, and visual identity across episodes. Use before generating any serialized illustrated story. Use when starting any serialized illustrated story, webtoon, comic, or recurring-character visual series for [your channel]/[your brand]. Not for one-off illustration with no recurring characters; a simple style note suffices.
- **Category:** webtoon | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 77 lines
- **Tags/topics:** agent-skills, webtoon, maintain-character-consistency, character, consistency, bible
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill maintain-character-consistency`
- **Example prompt:** "Use maintain-character-consistency for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [maintain-character-consistency/SKILL.md](maintain-character-consistency/SKILL.md)

## 4. publish-cliffhanger-series — Tier S

- **Description:** Publish serialized webtoon/short-video episodes with a caption formula, consecutive-part scheduling, genuine comment handling, AI-content disclosure, and arc-level analytics. Use when releasing a multi-part cliffhanger series on short-form platforms. Not for parts are not produced or firmly planned — never promise a part that is not ready or scheduled.
- **Category:** webtoon | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 78 lines
- **Tags/topics:** agent-skills, webtoon, publish-cliffhanger-series, cliffhanger, publishing, analytics
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill publish-cliffhanger-series`
- **Example prompt:** "Use publish-cliffhanger-series for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [publish-cliffhanger-series/SKILL.md](publish-cliffhanger-series/SKILL.md)

## 5. color-grade-videos — Tier S

- **Description:** Grade graphics reels identically with one locked ffmpeg chain (deband, grain, master S-curve with highlight shoulder, saturation control), freeze it into a versioned Hald LUT, deliver Rec.709 limited range, and pass a numeric signalstats QC gate on every file. Use when final encode of every graphics-led vertical reel in a series. Not for photographic or face-camera footage as the main content; use the face exception only for inserts.
- **Category:** video | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 127 lines
- **Tags/topics:** agent-skills, video, color-grade-videos, color, grading
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill color-grade-videos`
- **Example prompt:** "Use color-grade-videos for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [color-grade-videos/SKILL.md](color-grade-videos/SKILL.md)

## 6. create-gaming-stream-clips — Tier S

- **Description:** Turn long game streams into clean vertical clips through a guided workflow — choose count, recency, and style; find the most-viewed suitable streams; skip menus and waiting; pick funny or shocking gameplay moments; render 9:16 clips with hook text and captions plus a posting pack. Works for any game topic. Use when clipping a stream or streamer into short vertical videos for short-form platforms. Not for for creators who do not allow clipping. Only clip creators who permit it, including through paid clipping programmes where applicable.
- **Category:** video | **Author:** RespawnSaad | **License:** MIT | **Version:** 2.0.0 | **Size:** 228 lines + 9 references + 6 scripts
- **Tags/topics:** agent-skills, video, create-gaming-stream-clips, game, stream, clips
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill create-gaming-stream-clips`
- **Example prompt:** "Use create-gaming-stream-clips for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [create-gaming-stream-clips/SKILL.md](create-gaming-stream-clips/SKILL.md)

## 7. animate-video-graphics — Tier S

- **Description:** Animate text and graphics in short vertical videos with five locked easing tokens, anticipation-overshoot-settle builds, layer discipline, stagger caps, mask reveals, a six-transition grammar, camera language, and per-scene timing budgets at 30fps. Use when every animated short-form video, inside your reel or explainer pipeline. This skill owns how elements move. Not for live-action footage where camera movement is the motion; use cinematography rules instead.
- **Category:** video | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 128 lines
- **Tags/topics:** agent-skills, video, animate-video-graphics, motion, graphics
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill animate-video-graphics`
- **Example prompt:** "Use animate-video-graphics for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [animate-video-graphics/SKILL.md](animate-video-graphics/SKILL.md)

## 8. edit-sound-off-reels — Tier S

- **Description:** Assemble illustrated suspense/story panels into muted-first 1080x1920 vertical Reels/shorts with panel timing, varied camera moves, hard cuts, licensed music, synced SFX, and export QC. Use in CapCut Desktop, DaVinci Resolve, Premiere Pro, or an equivalent editor. Use when assembling serialized illustrated/webtoon panels, comic panels, or storyboard art into 9:16 short video for [your channel]. Not for panels are not final (continuity/lettering unchecked) — fix panels first; editing cannot rescue drift or garbled text.
- **Category:** video | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 80 lines
- **Tags/topics:** agent-skills, video, edit-sound-off-reels, muted, first, reel
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill edit-sound-off-reels`
- **Example prompt:** "Use edit-sound-off-reels for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [edit-sound-off-reels/SKILL.md](edit-sound-off-reels/SKILL.md)

## 9. test-remarkable-video-ideas — Tier S

- **Description:** Test whether a short-video idea, clip moment, title, hook, thumbnail, or first comment is truly remarkable before production. Use to score candidate moments, reject familiar ideas, and frame the one expectation-breaking beat honestly. Use when choosing between candidate clips, topics, or video ideas. Not for as a substitute for rights, permission, or platform-policy checks.
- **Category:** seo-content | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 154 lines
- **Tags/topics:** agent-skills, seo-content, test-remarkable-video-ideas, purple
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill test-remarkable-video-ideas`
- **Example prompt:** "Use test-remarkable-video-ideas for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [test-remarkable-video-ideas/SKILL.md](test-remarkable-video-ideas/SKILL.md)

## 10. fix-zero-view-shorts — Tier S

- **Description:** Diagnose why a YouTube Short has zero or stuck views and fix the cause legally. Use for per-video 0-view diagnosis, pre-upload originality checks, and weekly channel-mix audits for clip or new channels. Use when A public Short is at 0 views after roughly 24 hours. Not for to diagnose a scheduled, private, or unlisted video. Zero views there is normal.
- **Category:** video | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 145 lines
- **Tags/topics:** agent-skills, video, fix-zero-view-shorts, shorts, zero, views
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill fix-zero-view-shorts`
- **Example prompt:** "Use fix-zero-view-shorts for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [fix-zero-view-shorts/SKILL.md](fix-zero-view-shorts/SKILL.md)

## 11. letter-webtoon-panels — Tier S

- **Description:** Add readable speech bubbles, comic sound effects, titles, and part badges to vertical webtoon panels and covers for mobile-first short video. Use when panels are approved and dialogue is locked. Not for artwork or script is still changing — lettering last prevents rework.
- **Category:** webtoon | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 56 lines
- **Tags/topics:** agent-skills, webtoon, letter-webtoon-panels, speech, bubble, lettering
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill letter-webtoon-panels`
- **Example prompt:** "Use letter-webtoon-panels for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [letter-webtoon-panels/SKILL.md](letter-webtoon-panels/SKILL.md)

## 12. write-suspense-webtoons — Tier S

- **Description:** Create original serialized suspense webtoon stories for 30–45 second vertical episodes: hook, beats, short dialogue, honest cliffhanger, and multi-part arcs. Use when writing a new suspense, mystery, thriller, or crime-awareness webtoon episode or arc. Not for copying another creator's characters, scripts, titles, scenes, or identity.
- **Category:** webtoon | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 56 lines
- **Tags/topics:** agent-skills, webtoon, write-suspense-webtoons, suspense, webtoon, story
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill write-suspense-webtoons`
- **Example prompt:** "Use write-suspense-webtoons for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [write-suspense-webtoons/SKILL.md](write-suspense-webtoons/SKILL.md)

## 13. write-webtoon-panel-prompts — Tier S

- **Description:** Write image prompts and direct generation of vertical webtoon panels with consistent characters, cinematic composition, and clean space reserved for speech bubbles. Use when generating illustrated panels for a webtoon, comic, or storyboard episode. Not for baking dialogue text into generated images.
- **Category:** webtoon | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 56 lines
- **Tags/topics:** agent-skills, webtoon, write-webtoon-panel-prompts, webtoon, panel, prompt
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill write-webtoon-panel-prompts`
- **Example prompt:** "Use write-webtoon-panel-prompts for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [write-webtoon-panel-prompts/SKILL.md](write-webtoon-panel-prompts/SKILL.md)

## 14. earn-from-clipping-campaigns — Tier S

- **Description:** Monetise short-form clipping honestly through content-reward campaigns, a workflow product, a free community funnel, and affiliates — without selling footage or promising income. Use when earning from clipping streams/games into Shorts, Reels, or TikToks. Not for selling clip packs of other creators' footage, reselling someone else's assets, or lifetime-access offers where the platform bans them.
- **Category:** video | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 58 lines
- **Tags/topics:** agent-skills, video, earn-from-clipping-campaigns, whop, clipping, monetization
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill earn-from-clipping-campaigns`
- **Example prompt:** "Use earn-from-clipping-campaigns for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [earn-from-clipping-campaigns/SKILL.md](earn-from-clipping-campaigns/SKILL.md)

## 15. manage-youtube-channels — Tier S

- **Description:** Run a YouTube channel end to end as a disciplined ten-stage pipeline from research to engagement, with evidence gates, honest metrics, controlled experiments, and approval before anything publishes. Use for channel planning, scripts, packaging, publishing, reviews, and comment operations. Use when planning a content calendar or editorial strategy. Not for to publish without the channel owner's explicit approval for that video.
- **Category:** video | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 182 lines
- **Tags/topics:** agent-skills, video, manage-youtube-channels, youtube, operator
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill manage-youtube-channels`
- **Example prompt:** "Use manage-youtube-channels for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [manage-youtube-channels/SKILL.md](manage-youtube-channels/SKILL.md)

## 16. check-ai-content-quality — Tier A

- **Description:** Fail-closed quality assurance for AI-assisted content: a 92/100 scored gate, automatic critical failures, rights and safety checks, and independent verification before publishing. Use when final check on any AI-assisted post, tutorial, video script, or listing before approval/publishing. Not for rubber-stamping your own draft without independently re-opening sources.
- **Category:** ai-ops | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 62 lines
- **Tags/topics:** agent-skills, ai-ops, check-ai-content-quality, content
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill check-ai-content-quality`
- **Example prompt:** "Use check-ai-content-quality for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [check-ai-content-quality/SKILL.md](check-ai-content-quality/SKILL.md)

## 17. research-ai-seo-keywords — Tier A

- **Description:** Find the exact words an audience searches for, match each post to one searchable phrase and intent, and produce per-post SEO output without invented volumes or ranking guarantees. Use when before drafting any post, tutorial, video, or pin. Not for selling secret ranking factors or guaranteed inclusion in AI answers.
- **Category:** seo-content | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 58 lines
- **Tags/topics:** agent-skills, seo-content, research-ai-seo-keywords, discovery
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill research-ai-seo-keywords`
- **Example prompt:** "Use research-ai-seo-keywords for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [research-ai-seo-keywords/SKILL.md](research-ai-seo-keywords/SKILL.md)

## 18. verify-ai-tool-claims — Tier A

- **Description:** Verify AI tool prices, free-tier limits, features, and availability from primary sources before publishing, using a traceable claim ledger with confidence levels and supported wording. Use when before drafting any Top-N list, tutorial, news post, agent build, or comparison that names tools. Not for pure opinion or experience pieces that make no factual tool claims.
- **Category:** ai-ops | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 101 lines
- **Tags/topics:** agent-skills, ai-ops, verify-ai-tool-claims, tool, research
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill verify-ai-tool-claims`
- **Example prompt:** "Use verify-ai-tool-claims for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [verify-ai-tool-claims/SKILL.md](verify-ai-tool-claims/SKILL.md)

## 19. write-blog-posts — Tier A

- **Description:** Write long-form blog posts that are true, original, readable, and honest, with a claim sheet, information-gain test, title system, anti-slop editing, a numbered pre-publish gate, and a 100-point quality rubric. Use when writing a new post of any type: how-to, listicle, news/trends, opinion, review, case study, explainer, comparison. Not for short-form social copy, video scripts, or email copy; each has its own constraints.
- **Category:** seo-content | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 148 lines
- **Tags/topics:** agent-skills, seo-content, write-blog-posts, blog, writing
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill write-blog-posts`
- **Example prompt:** "Use write-blog-posts for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [write-blog-posts/SKILL.md](write-blog-posts/SKILL.md)

## 20. design-carousel-visuals — Tier A

- **Description:** Design premium mobile-first carousels, thumbnails, prompt cards, and pins with real interfaces, readable type, clear hierarchy, per-post themes inside a configurable brand palette, exact platform dimensions, and a visual quality gate. Use when every carousel, thumbnail brief, prompt card, and pin visual. Not for logos and brand identity design; those need a dedicated identity process.
- **Category:** video | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 105 lines
- **Tags/topics:** agent-skills, video, design-carousel-visuals, carousel, thumbnail, design
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill design-carousel-visuals`
- **Example prompt:** "Use design-carousel-visuals for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [design-carousel-visuals/SKILL.md](design-carousel-visuals/SKILL.md)

## 21. apply-jobs-for-candidates — Tier A

- **Description:** Apply to jobs and prepare outreach batches for a candidate with pre-submit and pre-batch gates, verified facts only, daily-limit arithmetic, and visible running and closing tallies. Use when an agent or assistant applies to jobs or sends outreach on someone's behalf. Not for the candidate has not provided verified facts or ordered role categories — collect those first.
- **Category:** ai-ops | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 59 lines
- **Tags/topics:** agent-skills, ai-ops, apply-jobs-for-candidates, delegated, application, gate
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill apply-jobs-for-candidates`
- **Example prompt:** "Use apply-jobs-for-candidates for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [apply-jobs-for-candidates/SKILL.md](apply-jobs-for-candidates/SKILL.md)

## 22. write-youtube-descriptions — Tier A

- **Description:** Write unique, search-friendly YouTube descriptions for Shorts and long-form videos with a two-line fresh hook, credit, single CTA, honest disclaimer, 3-5 hashtags, and evidence-labelled rules that separate verified platform guidance from folklore. Use when every Shorts and long-form upload, before publishing. Not for titles, thumbnails, or community posts, except where the description must agree with them.
- **Category:** seo-content | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 140 lines
- **Tags/topics:** agent-skills, seo-content, write-youtube-descriptions, description, writing
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill write-youtube-descriptions`
- **Example prompt:** "Use write-youtube-descriptions for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [write-youtube-descriptions/SKILL.md](write-youtube-descriptions/SKILL.md)

## 23. grow-gaming-channels — Tier A

- **Description:** Grow a gaming short-video channel with original commentary: gap-hunt story selection, a daily news workflow, source tiers, and a be-first speed playbook. Use when planning, scripting, or picking the next gaming Short/Reel/TikTok. Not for re-uploading another creator's footage as the content.
- **Category:** video | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 59 lines
- **Tags/topics:** agent-skills, video, grow-gaming-channels, gaming, channel, growth
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill grow-gaming-channels`
- **Example prompt:** "Use grow-gaming-channels for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [grow-gaming-channels/SKILL.md](grow-gaming-channels/SKILL.md)

## 24. write-human-comment-replies — Tier A

- **Description:** Write comment and DM replies that read like a real, sharp, caring human, matching the commenter's language and energy, referencing their actual words, avoiding generic AI texture, with handling rules for spam, hostility, complaints, caps, and queues. Use when first-hour comment passes after publishing. Not for automated engagement, engagement bait, or replying to inflate metrics. This skill is for genuine conversation only.
- **Category:** seo-content | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 107 lines
- **Tags/topics:** agent-skills, seo-content, write-human-comment-replies, human, reply
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill write-human-comment-replies`
- **Example prompt:** "Use write-human-comment-replies for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [write-human-comment-replies/SKILL.md](write-human-comment-replies/SKILL.md)

## 25. verify-social-posts — Tier A

- **Description:** Verify social posts before and after publishing across platforms, with correct-account checks, duplicate detection, byte-for-byte caption comparison, media and formatting checks, uncertain-write handling, lag re-reads, and concurrent-run guards. Use when before publishing or scheduling any post, on any platform. Not for as a substitute for reviewing content quality before it is approved. QA proves fidelity, not merit.
- **Category:** seo-content | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 115 lines
- **Tags/topics:** agent-skills, seo-content, verify-social-posts, post, publish
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill verify-social-posts`
- **Example prompt:** "Use verify-social-posts for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [verify-social-posts/SKILL.md](verify-social-posts/SKILL.md)

## 26. design-youtube-thumbnails — Tier A

- **Description:** Design, render, and test high-click-through YouTube thumbnails for long-form and Shorts from supplied artwork and a title. Use when making, reviewing, or iterating thumbnail copy, layout, or title-plus-thumbnail packaging. Not for to package a claim the video does not deliver.
- **Category:** video | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 152 lines
- **Tags/topics:** agent-skills, video, design-youtube-thumbnails, thumbnail, design
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill design-youtube-thumbnails`
- **Example prompt:** "Use design-youtube-thumbnails for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [design-youtube-thumbnails/SKILL.md](design-youtube-thumbnails/SKILL.md)

## 27. optimize-tiktok-videos — Tier A

- **Description:** Optimise TikTok profile, captions, hashtags, covers, cadence, and analytics for search and For You discovery, with originality and rights gates first. Use when setting up or fixing a TikTok profile for a creator/gaming account. Not for building the channel on raw re-uploads of other creators' clips.
- **Category:** seo-content | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 61 lines
- **Tags/topics:** agent-skills, seo-content, optimize-tiktok-videos, tiktok, video
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill optimize-tiktok-videos`
- **Example prompt:** "Use optimize-tiktok-videos for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [optimize-tiktok-videos/SKILL.md](optimize-tiktok-videos/SKILL.md)

## 28. create-top-five-rankings — Tier A

- **Description:** Produce Top 5 rankings and comparisons that earn their order through explicit weighted criteria, verified evidence per entry, and an honest hands-on versus desk-researched label. Use for any ranked list or best-for claim. Use when any Top 5, ranked list, or comparison post, video, or carousel. Not for when five credible entries cannot be verified. Publish a smaller shortlist or "options to compare" instead.
- **Category:** seo-content | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 139 lines
- **Tags/topics:** agent-skills, seo-content, create-top-five-rankings, top5, rankings
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill create-top-five-rankings`
- **Example prompt:** "Use create-top-five-rankings for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [create-top-five-rankings/SKILL.md](create-top-five-rankings/SKILL.md)

## 29. scan-weekly-trends — Tier A

- **Description:** Produce a weekly, evidence-tagged trend scan that separates fact, signal, and speculation and ranks candidates by relevance to your audience and offer. Use before content planning, product decisions, or responding to a major launch or policy change. Use when weekly, before the planning cycle that will absorb it. Not for as a publishing step. A scan proposes; a plan with its own quality gates disposes.
- **Category:** seo-content | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 120 lines
- **Tags/topics:** agent-skills, seo-content, scan-weekly-trends, trend, intelligence
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill scan-weekly-trends`
- **Example prompt:** "Use scan-weekly-trends for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [scan-weekly-trends/SKILL.md](scan-weekly-trends/SKILL.md)

## 30. position-from-verified-skills — Tier A

- **Description:** Choose a niche and build a portfolio, profile, CV, or service page only from verified skills, proof, and constraints, so market research never positions someone as an expert in work they cannot yet deliver. Use before niche selection, personal branding, pricing, or profile rewrites. Use when choosing a niche, specialisation, or service direction. Not for to inflate a profile for a specific application. Requirements not honestly met are not claimed.
- **Category:** ai-ops | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 114 lines
- **Tags/topics:** agent-skills, ai-ops, position-from-verified-skills, verified, positioning, gate
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill position-from-verified-skills`
- **Example prompt:** "Use position-from-verified-skills for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [position-from-verified-skills/SKILL.md](position-from-verified-skills/SKILL.md)

## 31. write-short-video-posts — Tier A

- **Description:** Write short-video post copy — title, description, tags, hashtags, pinned comment, community post — that can be found in search and chosen in the feed, with evidence-labelled rules. Use when publishing Shorts or similar vertical video on a gaming or creator channel. Not for retro-editing published videos repeatedly to chase performance.
- **Category:** seo-content | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 60 lines
- **Tags/topics:** agent-skills, seo-content, write-short-video-posts, video, post, writing
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill write-short-video-posts`
- **Example prompt:** "Use write-short-video-posts for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [write-short-video-posts/SKILL.md](write-short-video-posts/SKILL.md)

## 32. write-retention-video-scripts — Tier A

- **Description:** Write short-form and long-form video scripts that hold attention through an immediate hook, early visible proof, purposeful pacing, and honest claims. Use for Shorts scripts, long-form outlines, and retention reviews of existing scripts. Use when writing a short-form script of about 60 seconds or less. Not for to promise monetisation, views, virality, or income. Never promise outcomes you do not control.
- **Category:** video | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 135 lines
- **Tags/topics:** agent-skills, video, write-retention-video-scripts, video, script, retention
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill write-retention-video-scripts`
- **Example prompt:** "Use write-retention-video-scripts for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [write-retention-video-scripts/SKILL.md](write-retention-video-scripts/SKILL.md)

## 33. optimize-shorts-discovery — Tier A

- **Description:** Build a complete discovery package for a short video — title, description keywords, tags, hashtags, hook, thumbnail direction, and first comment — grounded in labelled evidence. Use before uploading any Short or clip-based video. Use when before uploading any Short, clip, or short-form video. Not for as protection against reused-content or copyright enforcement. Transformation must be in the video.
- **Category:** seo-content | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 140 lines
- **Tags/topics:** agent-skills, seo-content, optimize-shorts-discovery, viral
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill optimize-shorts-discovery`
- **Example prompt:** "Use optimize-shorts-discovery for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [optimize-shorts-discovery/SKILL.md](optimize-shorts-discovery/SKILL.md)

## 34. audit-website-accessibility — Tier B

- **Description:** Audit a web page or site against WCAG 2.2 AA and Core Web Vitals before publishing, combining automated checks with keyboard, zoom/reflow, and manual review. Use before launch, after a redesign, or when fixing accessibility or speed complaints. Use when publishing or relaunching a portfolio, landing page, store, or content site. Not for you need a formal legal conformance certification — that requires a qualified auditor and assistive-technology testing beyond this skill.
- **Category:** web-business | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 79 lines
- **Tags/topics:** agent-skills, web-business, audit-website-accessibility, a11y, performance, audit
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill audit-website-accessibility`
- **Example prompt:** "Use audit-website-accessibility for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [audit-website-accessibility/SKILL.md](audit-website-accessibility/SKILL.md)

## 35. build-ai-agent-automations — Tier B

- **Description:** Teach and build repeatable AI agent and workflow automations a beginner can follow: exact steps, full prompts, honestly priced free tiers, test runs, limits, and security. Use when building or teaching an automation: research agent, inbox triage, content repurposing, lead follow-up drafting. Not for presenting a paid-only path as free, or self-hosted free software without its server/upkeep cost.
- **Category:** ai-ops | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 58 lines
- **Tags/topics:** agent-skills, ai-ops, build-ai-agent-automations, agents, automation
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill build-ai-agent-automations`
- **Example prompt:** "Use build-ai-agent-automations for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [build-ai-agent-automations/SKILL.md](build-ai-agent-automations/SKILL.md)

## 36. track-content-experiments — Tier B

- **Description:** Run a lightweight analytics and experiment log that measures qualified conversions (enquiries, calls, sales) instead of vanity metrics, changing one variable at a time. Use for weekly reviews of a site, profile, or content channel. Use when reviewing a portfolio site, social profile, channel, or landing page weekly. Not for traffic is so low that no signal exists yet — first fix distribution/offer clarity, log baseline only.
- **Category:** web-business | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 75 lines
- **Tags/topics:** agent-skills, web-business, track-content-experiments, analytics, experiment
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill track-content-experiments`
- **Example prompt:** "Use track-content-experiments for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [track-content-experiments/SKILL.md](track-content-experiments/SKILL.md)

## 37. build-astro-websites — Tier B

- **Description:** Build a fast static portfolio or marketing site with Astro and Tailwind CSS, semantic HTML, optimised images, and minimal JavaScript via islands only where interactivity earns it. Use for portfolios, landing pages, and content sites that do not need a backend. Use when building a portfolio, one-page offer site, landing page, or small content/blog site for [your brand]. Not for the product needs authenticated dashboards, real-time data, or heavy client-side state — use an app framework instead.
- **Category:** web-business | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 76 lines
- **Tags/topics:** agent-skills, web-business, build-astro-websites, astro, static, builder
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill build-astro-websites`
- **Example prompt:** "Use build-astro-websites for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [build-astro-websites/SKILL.md](build-astro-websites/SKILL.md)

## 38. rank-blogger-blogs — Tier B

- **Description:** Set up and grow a Blogger blog for Google search on a zero budget with no plugins, covering setup, keyword research, on-page and technical SEO, indexing, tracking, backlinks, canonical discipline, and a pre-publish gate. Use when setting up a new Blogger blog, or fixing one that does not rank. Not for writing craft itself (thesis, structure, editing); use a write-blog-posts skill for that.
- **Category:** seo-content | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 139 lines
- **Tags/topics:** agent-skills, seo-content, rank-blogger-blogs, blogger, ranking
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill rank-blogger-blogs`
- **Example prompt:** "Use rank-blogger-blogs for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [rank-blogger-blogs/SKILL.md](rank-blogger-blogs/SKILL.md)

## 39. deploy-cloudflare-websites — Tier B

- **Description:** Deploy a static site to Cloudflare Pages with a custom domain, HTTPS, www-to-apex (or apex-to-www) redirect, analytics, and Search Console verification, in the correct order to avoid DNS and duplicate-index problems. Use when launching or moving a static portfolio or marketing site. Not for the site needs a server/backend beyond Pages Functions — plan that architecture explicitly instead of forcing static hosting.
- **Category:** web-business | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 79 lines
- **Tags/topics:** agent-skills, web-business, deploy-cloudflare-websites, cloudflare, deploy, domain
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill deploy-cloudflare-websites`
- **Example prompt:** "Use deploy-cloudflare-websites for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [deploy-cloudflare-websites/SKILL.md](deploy-cloudflare-websites/SKILL.md)

## 40. schedule-facebook-instagram-posts — Tier B

- **Description:** Schedule Facebook Page posts and publish Instagram posts reliably with duplicate guards and live verification before any retry. Use when a business-suite route fails, when scheduling from native composers, or when a timed publish must not double-post. Not for without approved final copy and media. Keep one caption file per slot as the single source of truth.
- **Category:** seo-content | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 110 lines
- **Tags/topics:** agent-skills, seo-content, schedule-facebook-instagram-posts, scheduling
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill schedule-facebook-instagram-posts`
- **Example prompt:** "Use schedule-facebook-instagram-posts for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [schedule-facebook-instagram-posts/SKILL.md](schedule-facebook-instagram-posts/SKILL.md)

## 41. turn-feedback-into-fixes — Tier B

- **Description:** Turn every customer question, comment, objection, or refund into a classified, routed, fixed, and verified improvement, with a feedback log, root-cause discipline, and escalation rules, without turning every request into a product feature. Use when any customer question, comment, objection, refund request, support email, or review about a product or its content. Not for spam, bots, and abuse with no genuine signal; log and skip.
- **Category:** ai-ops | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 100 lines
- **Tags/topics:** agent-skills, ai-ops, turn-feedback-into-fixes, feedback, loop
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill turn-feedback-into-fixes`
- **Example prompt:** "Use turn-feedback-into-fixes for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [turn-feedback-into-fixes/SKILL.md](turn-feedback-into-fixes/SKILL.md)

## 42. test-gumroad-listings — Tier B

- **Description:** Regression-test a Gumroad product after every change so name, price, description, version, previews, download file, claims, refund info, and links stay exactly as intended, using API snapshots, single-change discipline, diffing, and live-page verification. Use when after every product change: description edit, price change, cover change, file replacement, tag change, or any other listing update. Not for as a substitute for reviewing the change itself. Regression QA proves the listing matches intent; it does not prove the intent was good.
- **Category:** web-business | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 95 lines
- **Tags/topics:** agent-skills, web-business, test-gumroad-listings, gumroad, regression
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill test-gumroad-listings`
- **Example prompt:** "Use test-gumroad-listings for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [test-gumroad-listings/SKILL.md](test-gumroad-listings/SKILL.md)

## 43. write-honest-positioning-copy — Tier B

- **Description:** Write portfolio or landing-page positioning copy with one audience, one transformation, plain language, and no invented proof. Use for hero sections, service pages, and profile headlines where trust matters more than hype. Use when writing or rewriting a portfolio hero, service page, profile headline, or offer section for [your brand]. Not for you have no defined audience or offer yet — decide those first; copy cannot fix an undefined product.
- **Category:** web-business | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 77 lines
- **Tags/topics:** agent-skills, web-business, write-honest-positioning-copy, honest, positioning, copy
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill write-honest-positioning-copy`
- **Example prompt:** "Use write-honest-positioning-copy for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [write-honest-positioning-copy/SKILL.md](write-honest-positioning-copy/SKILL.md)

## 44. create-checklist-lead-magnet — Tier B

- **Description:** Build a genuinely useful one-page checklist lead magnet with instant, non-deceptive delivery, a landing section, a DM/message script, and a printable version. Use to turn profile or page visitors into qualified enquiries without gated junk. Use when visitors view your profile/page but rarely enquire, and you need a low-friction first step. Not for the "checklist" would be generic advice anyone could generate in a minute; it will damage trust instead of building it.
- **Category:** web-business | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 76 lines
- **Tags/topics:** agent-skills, web-business, create-checklist-lead-magnet, lead, magnet, checklist
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill create-checklist-lead-magnet`
- **Example prompt:** "Use create-checklist-lead-magnet for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [create-checklist-lead-magnet/SKILL.md](create-checklist-lead-magnet/SKILL.md)

## 45. launch-on-linkedin — Tier B

- **Description:** Create a LinkedIn launch pack — value-first post, document carousel, screenshot visual, first-comment link, and DM follow-up plan — that delivers value without clicking and never uses engagement bait. Use when launching a portfolio, offer, or resource on LinkedIn. Not for there is nothing real to show yet — build the sample/resource first; a launch post about vapour destroys credibility.
- **Category:** web-business | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 77 lines
- **Tags/topics:** agent-skills, web-business, launch-on-linkedin, linkedin, launch, pack
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill launch-on-linkedin`
- **Example prompt:** "Use launch-on-linkedin for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [launch-on-linkedin/SKILL.md](launch-on-linkedin/SKILL.md)

## 46. add-website-motion — Tier B

- **Description:** Add CSS-first motion to a website that explains and guides attention without blocking content, causing layout shift, or harming keyboard and reduced-motion users. Use GSAP or similar only for a signature timeline that CSS cannot do cleanly. Use when A portfolio/landing page feels static and motion can clarify hierarchy or demonstrate the product (e.g. hover preview of work). Not for content is urgent/transactional (checkout, emergency info, forms) — speed and clarity beat delight there.
- **Category:** web-business | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 76 lines
- **Tags/topics:** agent-skills, web-business, add-website-motion, motion, with, restraint
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill add-website-motion`
- **Example prompt:** "Use add-website-motion for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [add-website-motion/SKILL.md](add-website-motion/SKILL.md)

## 47. check-social-platform-policy — Tier B

- **Description:** Keep posts inside current platform policy with correct AI-content disclosures, honest monetisation claims, upfront affiliate and sponsor disclosure, originality checks, and a per-post checklist verified against official guidance before publishing. Use when before any post that mentions income, monetisation, virality, or platform eligibility. Not for as legal advice. For contracts, tax, or regulated claims, consult a qualified professional in your jurisdiction.
- **Category:** ai-ops | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 99 lines
- **Tags/topics:** agent-skills, ai-ops, check-social-platform-policy, platform, policy, disclosure
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill check-social-platform-policy`
- **Example prompt:** "Use check-social-platform-policy for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [check-social-platform-policy/SKILL.md](check-social-platform-policy/SKILL.md)

## 48. design-portfolio-websites — Tier B

- **Description:** Design a proof-first, mobile-first one-page portfolio structure with a clear CTA map, hero above the fold, and a next-section peek that invites scrolling. Use before building or redesigning a freelancer, creator, or service portfolio. Use when planning a new portfolio/offer page for [your brand] or restructuring one that gets views but no enquiries. Not for the offer/audience is undefined — positioning comes first; structure cannot rescue vagueness.
- **Category:** web-business | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 79 lines
- **Tags/topics:** agent-skills, web-business, design-portfolio-websites, portfolio, blueprint
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill design-portfolio-websites`
- **Example prompt:** "Use design-portfolio-websites for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [design-portfolio-websites/SKILL.md](design-portfolio-websites/SKILL.md)

## 49. write-pricing-faq-pages — Tier B

- **Description:** Present approved pricing tiers and an honest FAQ that handles objections without invented scope, turnaround, guarantees, or popularity claims. Use for service pricing sections, proposals, and offer pages. Use when building or revising a pricing section, offer page, or proposal template. Not for scope and prices are not yet decided/confirmed — decide them first; never publish placeholder figures as real.
- **Category:** web-business | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 77 lines
- **Tags/topics:** agent-skills, web-business, write-pricing-faq-pages, pricing, objection
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill write-pricing-faq-pages`
- **Example prompt:** "Use write-pricing-faq-pages for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [write-pricing-faq-pages/SKILL.md](write-pricing-faq-pages/SKILL.md)

## 50. write-ai-tutorial-prompts — Tier B

- **Description:** Write copy-ready AI tutorial prompts as a complete 8-part block (title, prompt, placeholders, tool, how to use, expected output, iteration prompt, limitations) so readers can run the workflow without guessing, with verification and data-safety built in. Use when any tutorial post that teaches an AI task, workflow, model, or use case. Not for opinion or news content that teaches no workflow; do not bolt a prompt onto it for decoration.
- **Category:** seo-content | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 114 lines
- **Tags/topics:** agent-skills, seo-content, write-ai-tutorial-prompts, prompt, writing
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill write-ai-tutorial-prompts`
- **Example prompt:** "Use write-ai-tutorial-prompts for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [write-ai-tutorial-prompts/SKILL.md](write-ai-tutorial-prompts/SKILL.md)

## 51. build-sample-clip-breakdowns — Tier B

- **Description:** Build honest, labelled sample clip breakdowns that prove editing judgment without implying client work, results, or endorsement. Use when building a portfolio sample from your own, licensed, public-domain, or explicitly permitted footage. Not for you lack rights or permission for the source and would imply it is client work.
- **Category:** web-business | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 58 lines
- **Tags/topics:** agent-skills, web-business, build-sample-clip-breakdowns, sample, breakdown, builder
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill build-sample-clip-breakdowns`
- **Example prompt:** "Use build-sample-clip-breakdowns for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [build-sample-clip-breakdowns/SKILL.md](build-sample-clip-breakdowns/SKILL.md)

## 52. set-seo-social-cards — Tier B

- **Description:** Set title, meta description, canonical, structured data, Open Graph and social cards so pages are understood by search engines and preview correctly when shared. Use when launching or redesigning a website, landing page, portfolio, blog, or product page. Not for private, staging, login, or checkout pages that should be noindex.
- **Category:** seo-content | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 61 lines
- **Tags/topics:** agent-skills, seo-content, set-seo-social-cards, social, card
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill set-seo-social-cards`
- **Example prompt:** "Use set-seo-social-cards for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [set-seo-social-cards/SKILL.md](set-seo-social-cards/SKILL.md)

## 53. design-website-visual-systems — Tier B

- **Description:** Create a premium, consistent visual system — type, colour, spacing, hero, social and carousel crops — that stays readable at thumbnail size on mobile and desktop. Use when designing a landing page, portfolio, product, or content template. Not for brand identity work that needs legal/trademark clearance — this system applies an identity, it does not clear one.
- **Category:** web-business | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 56 lines
- **Tags/topics:** agent-skills, web-business, design-website-visual-systems, visual, system, screenshot
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill design-website-visual-systems`
- **Example prompt:** "Use design-website-visual-systems for my project: [describe your goal, inputs and constraints]. Follow its quality gates and show me the checklist result."
- **What you get:** Purpose, when to use/not, required inputs, detailed step-by-step workflow, outputs, quality-gates checklist, failure modes & fixes, generic example. No fake guarantees.
- **File:** [design-website-visual-systems/SKILL.md](design-website-visual-systems/SKILL.md)

## 54. audit-agent-skills — Tier S

- **Description:** Audits a GitHub agent skill or skill pack, grades its premium level out of 100 with hard caps, checks security and installability, and produces a prioritised upgrade plan. Use when the user asks to audit, grade, review, score, improve, or update a SKILL.md skill or skills repository. Do not use for general code review, writing a skill from scratch, or executing an untrusted skill.
- **Category:** meta-quality | **Author:** RespawnSaad | **License:** MIT | **Version:** 1.0.0 | **Size:** 366 lines + 6 references + 5 read-only scripts + evals
- **Tags/topics:** agent-skills, claude-code-skill, codex-skill, skill-audit, quality-gate, security-audit, evals, github
- **Works with:** Claude Code, Codex, Cursor, Gemini CLI, Copilot, any SKILL.md agent
- **Install:** `npx skills add respawnsaad/respawnsaad-skills --skill audit-agent-skills`
- **Example prompt:** "Use audit-agent-skills to grade this skills repo: is it premium, is it safe to install, and what are the top five upgrades?"
- **What you get:** Read-only audit, security verdict, sandbox install test, eval evidence check, deterministic 100-point score with hard caps, prioritised upgrades, approval-only apply mode, periodic drift re-check. Never executes untrusted code, never auto-publishes.
- **File:** [audit-agent-skills/SKILL.md](audit-agent-skills/SKILL.md)
