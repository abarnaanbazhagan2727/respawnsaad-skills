---
name: write-ai-tutorial-prompts
description: "Write copy-ready AI tutorial prompts as a complete 8-part block (title, prompt, placeholders, tool, how to use, expected output, iteration prompt, limitations) so readers can run the workflow without guessing, with verification and data-safety built in. Use when any tutorial post that teaches an AI task, workflow, model, or use case. Not for opinion or news content that teaches no workflow; do not bolt a prompt onto it for decoration."
license: MIT
---

# AI Tutorial & Copy-Ready Prompt Writing

By RespawnSaad

## Purpose

Make every tutorial teach the exact prompt: role, context, task, inputs, constraints, output structure, quality checks, so a reader can run the workflow without guessing. "Ask the AI to do this" is incomplete and never ships. The prompt block is the proof of the tutorial's promise, and it is the save-worthy asset.

## When to use

- Any tutorial post that teaches an AI task, workflow, model, or use case.
- Any post whose hook promises "do X with AI".
- Prompt libraries, lead magnets, and documentation where readers will copy and run the prompt themselves.

## When not to use

- Opinion or news content that teaches no workflow; do not bolt a prompt onto it for decoration.
- Prompts for tasks you have not thought through: if you cannot state the expected output and limitations, you are not ready to teach it.
- Anything that instructs readers to paste credentials, private client data, or confidential records into a tool without checking its data controls first.

## Inputs

- The task the reader will accomplish: `[task]`, and the result they will create.
- Target reader and their starting materials: files, URLs, screenshots, or context they must provide.
- Recommended tool and model or mode, verified as currently available, including free-tier access: `[tool]`, `[model/mode]`.
- Whether you have actually run the prompt, and its real output if so.

## Core rules

- **Every tutorial carries the full 8-part prompt block.** Missing any part fails the quality gate.
- **Never promise a prompt produces perfect, accurate, or guaranteed results.** Always include a verification step for research, factual, and high-impact tasks.
- **Placeholders are explained and filled once.** A prompt with unexplained brackets is incomplete.
- **Expected output is labelled as an example if not actually generated.** Never present an invented output as a real result.
- **Limitations are visible, not buried:** where output may fail, hallucinate, need human review, or expose sensitive data.
- **Protect reader data.** Never tell readers to paste passwords, private client information, personal records, or confidential business data into a tool without checking its data controls first, and say so in the tutorial.
- **One call to action per post.** The prompt is the asset; the CTA asks for one action only.

## The 8-part prompt block (non-negotiable)

1. **PROMPT TITLE** — name the result the reader will create.
2. **COPY-READY PROMPT** — the full prompt in a readable code or card block, containing role, context, task, inputs, constraints, output structure, and quality checks.
3. **PLACEHOLDERS** — every `[insert your details]` field explained, plus one filled example.
4. **RECOMMENDED TOOL/MODEL** — tool and model or mode if it materially affects the result; verify availability and free-tier access on the day you publish.
5. **HOW TO USE** — numbered steps, including what files, URLs, screenshots, or context the reader must provide.
6. **EXPECTED OUTPUT** — realistic example or excerpt, labelled as an example if not actually generated.
7. **ITERATION PROMPT** — a follow-up prompt to improve, verify, or refine the first result.
8. **LIMITATIONS** — where the output may fail, hallucinate, require human review, or expose sensitive data.

## Prompt-writing craft

- **Role first, task second, output format last.** The model needs to know who it is, what to do, and what done looks like, in that order.
- **Constraints beat adjectives.** "Under 120 words, 5 bullets, no jargon" beats "make it good".
- **Output structure is a contract:** headings, bullet counts, table columns, word limits, specified, not hoped for.
- **Quality checks inside the prompt:** "Flag any claim you cannot support from the sources I gave you." Build verification into the prompt, not just the post around it.
- **One prompt, one job.** If the workflow needs two jobs, research then draft, write two prompts and number them.
- **Test the prompt once before publishing if possible.** If not tested, say so plainly and invite readers to report what it returned.

## Iteration prompt bank

- Verify: "Check every factual claim in your answer against the sources I provided. List any claim you cannot support, and remove it."
- Tighten: "Cut this to half the length. Keep every number and every named tool. Remove filler."
- Reframe: "Rewrite this for [audience], at [reading level], keeping the same facts."
- Compare: "Give me 2 alternative versions: one shorter, one more detailed. Tell me which you recommend and why."

## Visual treatment

Show the prompt as a readable code-style block or clean prompt card at minimum readable size on mobile; no tiny text. On carousels, the prompt gets its own slide or slides, never shrunk beside other content. On video, the prompt stays on screen long enough to read or screenshot, and is repeated in the caption or description.

## Step-by-step

1. Define the reader's result in one sentence; that becomes the prompt title.
2. Draft the prompt with role, context, task, inputs, constraints, output structure, and internal quality checks.
3. List every placeholder, explain it, and write one filled example end to end.
4. Verify the recommended tool and model availability, including free-tier limits, from the official source, and date the check.
5. Run the prompt yourself if possible; capture the real output or label the example honestly.
6. Write how-to-use steps, the iteration prompt, and limitations, including data-safety notes.
7. Assemble the 8-part block, design the visual treatment, and run the quality gate before publishing.

## Outputs

- A complete 8-part prompt block ready to copy.
- A filled placeholder example.
- Honest expected output, real or labelled.
- Limitations and data-safety notes in the open.

## Quality gates

- [ ] All 8 parts present; none merged into invisibility.
- [ ] Prompt contains role, context, task, inputs, constraints, output structure, quality checks.
- [ ] Every placeholder explained and filled once in the example.
- [ ] Tool and model availability verified and dated.
- [ ] Expected output real, or labelled as an example.
- [ ] Verification step included for factual or high-impact tasks.
- [ ] Limitations and data-safety warnings visible.
- [ ] Prompt readable at mobile size; one call to action only.
- [ ] Tested status stated honestly.

## Failure modes & fixes

- **Vague prompt, vague output.** Replace adjectives with constraints and specify the output structure as a contract.
- **Readers stall on brackets.** Explain each placeholder and show it filled; unexplained brackets are the top abandonment point.
- **Invented output presented as real.** Run the prompt or label the example; credibility is worth more than a tidy screenshot.
- **Tool or model no longer available as described.** Re-verify on publish day and update the recommendation, including free-tier reality.
- **Sensitive data pasted by readers.** Add explicit data-safety guidance and design placeholders so private data is summarised or anonymised first.

## Generic example

Title: "Turn meeting notes into a decision log." Prompt assigns the role of operations assistant, takes pasted notes as input, constrains output to a table of decision, owner, deadline, and open question, and instructs the model to flag anything it inferred rather than read. Placeholders explained with a filled example from a fictional meeting. Expected output shown from an actual run, trimmed and labelled. Iteration prompt asks for missing owners to be listed as questions. Limitations note that names and confidential details should be removed before pasting, and that inferred deadlines must be confirmed by a human.
