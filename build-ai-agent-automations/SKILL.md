---
name: build-ai-agent-automations
description: "Teach and build repeatable AI agent and workflow automations a beginner can follow: exact steps, full prompts, honestly priced free tiers, test runs, limits, and security. Use when building or teaching an automation: research agent, inbox triage, content repurposing, lead follow-up drafting. Not for presenting a paid-only path as free, or self-hosted free software without its server/upkeep cost."
license: MIT
---

# AI Agents and Workflow Automation

By RespawnSaad

## Purpose
Design repeatable AI agent/automation builds a beginner can actually follow — with exact steps, exact prompts, verified free tiers, honest limits, and a labelled test run. Free-first, never free-faked.

## When to use
- Building or teaching an automation: research agent, inbox triage, content repurposing, lead follow-up drafting.
- Choosing between tools such as n8n, Zapier, Make, or a custom script.
- Reviewing an automation tutorial before publishing it.

## When not to use
- Presenting a paid-only path as free, or self-hosted `free` software without its server/upkeep cost.
- Telling readers to paste passwords, private client data, or confidential material into tools without checking data controls.
- Showing a workflow as `working` when it has not been run.

## Inputs
- The problem, trigger, inputs, output destination, and who reviews the output.
- Tool accounts, current pricing/free-tier limits checked live with date, and API/model choice.
- Sample input data that is safe to test with (no secrets, no private client data).

## Step-by-step
1. **Problem and trigger.** State what starts the workflow (schedule, form, email, webhook, new row) and what done looks like. One workflow, one job.
2. **Honest tool choice.** Compare total cost, not sticker price: self-hosted community editions are free software but need a server and upkeep; hosted free tiers cap tasks/steps (for example, historically Zapier Free allowed 100 tasks/month and two-step automations — re-verify live before quoting). Record `last checked` date and source URL for every price/limit.
3. **Tool map.** Diagram nodes/steps before building: trigger → fetch → AI step → review → output. A clear custom diagram beats a fake screenshot.
4. **Step-by-step build.** Numbered steps with exact settings: trigger type, filters, model, temperature where relevant, output destination, and error branch.
5. **Full prompt block.** Every AI step carries its complete prompt: role, task, inputs, constraints, output format, examples, quality bar, and what to do when unsure. A tutorial that hides the prompt teaches nothing.
6. **Human review gate.** Drafts, sends, and publishes pass a person until error rates are measured. Automate preparation first; automate irreversible actions last, if ever.
7. **Test run, labelled.** Run with safe sample input; show input and output. If not run end-to-end, label it a build guide (`follow these steps — not yet run end-to-end`), never a demo.
8. **Limits and failure modes.** Rate limits, task caps, execution timeouts, hallucination risk, duplicate triggers, and cost guards: cap alerts, max items per run, and a kill switch.
9. **Security checklist.** Credentials live in the tool's vault/secret store only — never in prompts, docs, or screenshots. Least-privilege API keys, data-retention settings checked, private data minimised or redacted before any model call.
10. **No-code alternative.** Where the lead build is technical, give the hosted/no-code path and vice versa, with the trade-off stated. One call to action per tutorial.

## Outputs
- Build guide with tool map, exact steps, full prompt block, labelled test run, limits/failure modes, security checklist, and a no-code alternative.

## Quality gates
- [ ] Every price/free-tier claim verified live with date and source.
- [ ] Full prompt published; exact settings, not vibes.
- [ ] Test run real and labelled, or honestly marked not-yet-run.
- [ ] No secrets or private data in prompts, docs, or screenshots.
- [ ] Cost guards, error branch, and human review gate present.

## Failure modes and fixes
- **`Free` that costs:** self-hosting and overage fees surprise beginners. Fix: total-cost table with checked dates.
- **Hallucinated output sent automatically:** Fix: review gate and `when unsure, flag` prompt rule.
- **Runaway loop:** trigger fires on its own output. Fix: idempotency key, max items, kill switch.
- **Credential leak:** key pasted into a prompt or screenshot. Fix: vault storage and redaction check before publish.

## Generic example
Research agent: trigger = new topic row; fetch 3 sources; AI step drafts a brief using the full prompt block; human reviews; output = doc link back in the row. Test run uses a public topic; limits note the free-tier task cap and the date it was checked.
