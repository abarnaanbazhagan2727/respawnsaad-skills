# Eval Playbook — Prove the Skill Beats No Skill

By RespawnSaad. Premium means proven. If the evidence cannot be shown, the
skill is ordinary with premium packaging, and the rubric caps it at 74.

## Order of work

Write evals before extensive documentation. Start with at least three
scenarios, establish the baseline without the skill, then write only the
instructions that close the measured gaps.

## Trigger eval

The description is the trigger, so test it like one.

1. Write 10 should-trigger prompts in the words real users type, including
   file types, error messages, and near-boundary phrasing.
2. Write 10 should-not-trigger prompts: the nearest confusable jobs, general
   questions, and tasks owned by sibling skills.
3. Split into a tuning set and a held-out set. Tune the description on the
   tuning set only, a few iterations maximum, then judge once on held-out.
4. Target at least 90% should-fire and 90% should-not-fire on held-out.
5. Use substantive prompts. Trivial prompts may not trigger even a perfect
   skill, and that failure measures the prompt, not the skill.
6. Record agent, model, date, and the exact description tested. A trigger
   result without the description text is not reproducible.

## Task evals

1. At least three substantive tasks covering the core job, an edge case,
   and a missing-data or failure case.
2. Each task has pass-or-fail assertions graded with evidence quoted from
   the output, never vibes. Assertions check the output contract: format,
   completeness, correctness, and the missing-data rule.
3. Run with-skill against baseline, meaning no skill or the previous
   version, in parallel where possible. Same prompts, same model, same day.
4. Benchmark pass rate, time, and tokens as mean and spread across runs.
   One lucky run is an anecdote.
5. Subjective quality gets blind A/B comparison: the grader does not know
   which output used the skill.
6. Test across every model tier and agent the listing claims to support.
   Untested combinations are labelled claimed, not tested.

## Regression and CI

Keep trigger queries and task evals in the repository, for example
`evals/evals.json` and `evals/trigger-queries.json`. Run cheap validation on
every pull request and the model-backed suite on release branches or
nightly when cost matters. Record model, date, and pass rate with every
run. A description or workflow change without an eval run is an ungraded
change; say so in the pull request.

## Honesty rules

- Drafted evals are not passed evals. Absent evals cap the score at 74.
- Never tune on the held-out set, cherry-pick runs, or hide failing cases.
  Failing cases are the most valuable upgrade evidence in the report.
- Synthetic fixtures are labelled synthetic. Real user data never enters a
  public eval set without permission and redaction.
- When a model generation changes, prior eval results expire. Re-run before
  re-claiming the grade.

## Minimum publishable evidence

Trigger set with held-out result, three task evals with assertions,
baseline comparison, model and date recorded, and the raw outputs or a
reproduction command in the repository. Anything less is a claim, and
claims score zero.
