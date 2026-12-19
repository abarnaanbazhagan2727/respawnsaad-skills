---
name: produce-webtoon-series
description: "Autonomous end-to-end operator for premium serialized suspense webtoon short videos \u2014 research, story, character bible, panels, lettering, edit, sound, QC, publishing package, and analytics \u2014 with the human handling only login, payment, policy-sensitive decisions, and publish approval where the platform requires it. Use when running a recurring serialized illustrated-story series on [your channel] with a defined format and quality bar. Not for the story, characters, or style would copy another creator's heroine, stories, music, or identity \u2014 original work only."
license: MIT
---

# Autonomous Webtoon Operator

By RespawnSaad

## Purpose

Produce premium, original serialized suspense webtoon episodes (vertical short video) without routine human work. The operator runs a gated state machine, writes versioned artefacts and a manifest at every stage, and defaults to autonomous decisions when measurable quality gates pass. Routine choices are never dumped back on the human; only genuine human-only gates (login, payment, policy/legal decisions, required publish approval) escalate, with the exact decision stated.

## When to use / not use

**Use when:**
- Running a recurring serialized illustrated-story series on [your channel] with a defined format and quality bar.
- You want research → story → panels → lettering → edit → sound → QC → package → analytics handled as one pipeline.
- Quality can be expressed as measurable gates (counts, sizes, scores) rather than taste alone.

**Do not use when:**
- The story, characters, or style would copy another creator's heroine, stories, music, or identity — original work only; learn principles, never copy.
- Policy-sensitive content decisions are the point of the episode; those need a human decision before production.
- No one can perform the human-only gates (account login, payments, required manual upload); the pipeline will stall at publish.
- Platform rules for AI disclosure/music have not been verified for the destination; check current rules before the run.

## Inputs required

- Series premise/arc direction, target audience, language, episode length and panel format.
- Character bible/reference pack (or authority to create one first — see character-consistency practice: frozen, versioned references).
- Approved tools/models for image generation, lettering, editing, and sound, with licence terms for music/SFX.
- Publishing destination and its current AI-disclosure and music rules (verify in-platform).
- Quality thresholds below, adjusted deliberately if your format differs — changes recorded, not improvised mid-episode.

## Step-by-step workflow

**State machine:** RESEARCH → STORY → BIBLE → PANELS → LETTERING → EDIT → SOUND → QC → PACKAGE → HUMAN GATE IF REQUIRED → PUBLISH → ANALYTICS → LEARN

Every stage writes versioned artefacts and manifest entries: inputs, prompts, model/tool, scores, gate results, retries, licences, final file hash.

1. **Research.** Gather premise angles and audience signals; score premises (gate: ≥28/40 across hook, originality, producibility, policy safety). Policy risk must be low and the premise original before proceeding.
2. **Story.** Write 8 beats; each beat answers a question and opens a new one. Dialogue 55–75 words per episode; hook ≤6 words, readable within 2 seconds; cliffhanger = new information + an unanswered decision. Visual payoff or new information every 3–5 seconds.
3. **Bible.** Confirm the frozen reference pack: front, three-quarter left/right, profile, full body, expressions, wardrobe, locations, style lock. No panels until the bible gate passes.
4. **Panels.** Generate 7–8 text-free panels (letter separately — AI text garbles). Shot grammar: ECU hook → wide establishing → medium dialogue → insert clue → OTS/POV threat → silent reaction → wide reversal → ECU cliffhanger. At least 5 shot types per 8 panels; no identical consecutive framing. Frozen lead reference pack reused every panel.
5. **Lettering.** 1 speech bubble per panel by default, maximum 2; 7–9 words per bubble, maximum 12. Dialogue 42–54px at 1080px width, hook 64–84px, safe zones respected, contrast ≥4.5:1, spelling 100%. Reading load ≤15 characters/second per bubble.
6. **Edit.** Assemble 32–40 seconds total; punch zoom on reveals and 2–3 parallax-style panels; no uniform Ken Burns/mechanical zoompan. Silent panels 1.2–2s; payoff every ≤5s. Muted-comprehensible, sound-rewarding.
7. **Sound.** Licensed music/SFX with licence record filed; loudness about −14 LUFS, true peak ≤−1 dBTP (verify by measurement; platform normalisation varies). Silence beat before the cliffhanger. Muted pass must still make complete sense.
8. **QC (mandatory font/editing audit).** Generic font, rectangular fixed bubbles, part-number sticker burned into frame, uniform zoom, or unsynced generic audio = QC fail and rebuild. Check panels at 200% for hands/eyes, zero garbled text, no extra people, continuity 10/10 critical, cover face ≥40% of frame height with ≤5 words and 3:4-crop safety.
9. **Policy gate.** Adult characters for romantic/sexualised roles; no gore spectacle, trafficking spectacle, crime how-to, real-person likeness, copied story, or copied creator identity. Any flag pauses the pipeline (see failure modes).
10. **Package.** Final MP4, cover, caption (title/part, hook lines, one specific question/CTA, fixed hashtags, AI-illustrated fiction disclosure where required), licence records, QC report, manifest with final hash.
11. **Human gate if required.** Only: login/password/2FA/identity verification; payments/subscriptions/API keys; terms acceptance; policy-sensitive or legal decisions; in-app licensed-music selection if that route is used; final publish approval only when the platform/account requires manual upload or human review. Present the exact decision, not a menu of routine choices.
12. **Publish and analytics.** Publish/schedule per arc plan (consecutive parts). Log 48h and 7d metrics: skip/swipe, average percentage viewed, sends per reach, follows per reach, episode-to-episode retention, retention-dip panel. Record the arc decision and one rule update.

## Outputs

- Episode package: final MP4, cover, caption, licence records, QC report, manifest (inputs, prompts, tools, scores, retries, hash).
- Analytics log entry at 48h and 7d with retention-dip panel and rule update.
- If a gate cannot pass after recovery limits: exact gate, attempts made, and the single decision needed from the human.

## Quality gates checklist

- [ ] Premise ≥28/40, policy risk low, original.
- [ ] 8 beats, each answers + opens a question; dialogue 55–75 words; hook ≤6 words in ≤2s.
- [ ] Bible complete and frozen before panels.
- [ ] Panels: continuity 10/10 critical, hands/eyes pass at 200%, zero garbled text, no extra people, ≥5 shot types, no identical consecutive framing.
- [ ] Lettering: sizes, safe zone, ≥4.5:1 contrast, spelling 100%, ≤15 chars/sec reading load.
- [ ] Timing: 32–40s, silent panels 1.2–2s, payoff every ≤5s, muted pass.
- [ ] Sound: about −14 LUFS, true peak ≤−1 dBTP, licence record present (verify by measurement).
- [ ] Cover: face ≥40% frame height, ≤5 words, 3:4-crop safe.
- [ ] Policy gate passed; AI disclosure prepared per current platform rules.
- [ ] Analytics logged at 48h/7d; arc decision and rule update recorded.

## Failure modes & fixes

- **Identity drift / anatomy failure:** targeted edit → regenerate with stronger references → switch approved model → crop/reframe → rewrite the beat. Maximum 4 tries per panel before beat rewrite; never ship a known defect.
- **Dialogue overflow:** compress wording, split across panels, or cut the beat. Never shrink font below the gate.
- **Generic font/editing (QC fail):** default font, fixed rectangular bubbles, burned-in part sticker, uniform zoom, unsynced generic audio. Fix: rebuild lettering/edit to spec; re-audit before delivery.
- **Music claim:** replace with the pre-licensed backup track and re-render; file the new licence record.
- **Policy flag:** pause, preserve evidence, prepare an appeal draft, escalate the exact decision to the human. Do not mass-repost variants.
- **Underperformance:** apply relative analytics rules (compare within the series/arc), change one variable next episode, never mass-post variants or buy engagement.
- **Routine-choice dumping:** escalating decisions the gates already answer. Fix: decide autonomously when gates pass; escalate only human-only gates.

## Generic example

[Your channel] runs a 4-part suspense arc. Research scores three premises; the winner (34/40) becomes 8 beats, 63 dialogue words, hook "The archive was locked. From inside." Panels follow the shot grammar against the frozen bible; panel 5 drifts (hairstyle) and is regenerated on try 2. Lettering passes size/contrast/spelling; edit runs 36s with punch zoom on the reversal and silence before the cliffhanger; sound measures −14.2 LUFS, −1.3 dBTP. QC catches a generic bubble font — rebuilt before packaging. Human gate: manual upload approval only. 48h analytics show a retention dip at the dialogue-heavy panel; rule update logged: split bubbles earlier in Part 3.
