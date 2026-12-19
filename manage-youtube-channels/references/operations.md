# Youtube Operator — detailed reference

By RespawnSaad. Read this when executing the detailed steps; the core workflow and quality gates stay in `../SKILL.md`.

## Controlled experiments

- Arms: control plus up to 2 variants, sequential rotation. Results are interval deltas, not cumulative totals.
- Eligibility: every arm clears a minimum-impressions floor and at least 10 clicks, else inconclusive.
- Winner needs strong statistical evidence on click-through, best versus runner-up.
- Guardrails: retention drop and traffic-source shift within limits, else inconclusive even with a click-through lift.
- After the final arm, restore the control before presenting results. Never leave a test variant live silently.
- Adopting the winner is a separate confirmation. Simulated analytics can never advance an experiment.
- Owner approval at experiment start and again at adoption. Arm rotation touches live metadata; never silent.

## Discoverability preflight

Advisory checks on title, description, and transcript before publishing. They never silently change copy; dismissing a finding needs a reviewer reason.

1. Brand or topic entity appears naturally early.
2. Long transcript with no authority source: attach a reviewer-verified authority link.
3. Comparison intent in the title needs a structured comparison with consistent criteria and an explicit conclusion.
4. Paragraphs over about 150 words break into shorter spoken beats.
5. Question headings open with a direct answer under 60 words.
6. Overly complex answer wording gets simplified.
7. Units expanded on first mention.

## Production readiness gate

Before any batch run, small live probes that never upload: text request, narration request, channel-access check, temporary encode and decode, upload-metadata validation. Paid probes are separate opt-ins. A blocking failure halts generation and publishing until a later run passes. Results go stale after 24 hours; re-check daily.

## Operating rhythm

Adapt times to your timezone and cadence:

- Daily generation for the active strategy; skip if scheduled buffer already covers several days.
- Daily analytics backfill so every publication gets 24-hour and 7-day evidence, with rate-limit courtesy delays.
- Daily optimisation pass on low-scoring recent videos.
- Comment sync on a taper, not a constant poll.
- Weekly strategy review: top performers, publish-time check, pending recommendations.
- Periodic maintenance: backups and retention limits on analytics data.
- Health check on scheduled tasks; failures notify a human.

## Cost and credential controls

- One concurrent job; caps on paid generation; hybrid generation with paid assets only where they matter.
- Task IDs persisted so retries resume rather than repay.
- API keys and OAuth tokens live in secret storage or environment configuration, never in chat, documents, or repositories. Dashboard access stays local or authenticated.
- Verify the signed-in channel identity before any publish, metadata change, or reply.
