---
name: test-gumroad-listings
description: "Regression-test a Gumroad product after every change so name, price, description, version, previews, download file, claims, refund info, and links stay exactly as intended, using API snapshots, single-change discipline, diffing, and live-page verification. Use when after every product change: description edit, price change, cover change, file replacement, tag change, or any other listing update. Not for as a substitute for reviewing the change itself. Regression QA proves the listing matches intent; it does not prove the intent was good."
license: MIT
---

# Gumroad Regression QA

By RespawnSaad

## Purpose

Test a Gumroad product after every change so name, price, description, version, previews, download file, claims, refund information, and links stay exactly as intended. A change is not done until this regression passes. Listing editors, autosaves, and partial updates can silently alter fields you never touched; this skill catches that before customers do.

## When to use

- After every product change: description edit, price change, cover change, file replacement, tag change, or any other listing update.
- Before announcing a change anywhere: social posts, email, ads.
- After importing, duplicating, or migrating a product.
- Periodically, as a health check on a live listing that has not changed, to catch platform-side drift.

## When not to use

- As a substitute for reviewing the change itself. Regression QA proves the listing matches intent; it does not prove the intent was good.
- On a storefront you do not control or have API access to; use manual live-page checks there and say so.
- To publish claims you have not verified. Claims accuracy is a research task; this skill only proves the published text is the approved text.

## Inputs

- Product identifier: `[product id]`.
- API access for your own store, through the platform's official API and your own credentials, stored securely and never pasted into documents.
- The intended change, stated precisely before you make it: which field, from what, to what.
- The approved copy source: `[approved description]`, `[price]`, `[version]`, `[refund terms]`.
- The download file that should be attached: `[file name]`, `[file size]`, `[version]`.

## Step-by-step

1. **Snapshot the pre-change state** with an API GET of the product: name, price in cents, description (full copy plus a hash), file name and size, tags, preview URLs, refund information, and every link in the description. Save it as the rollback source, timestamped.
2. **State the intended diff** in one or two lines before touching anything: "Description paragraph 3 updated; nothing else changes." If you cannot state it, you are not ready to change it.
3. **Make one change only.** Text edits go through the API where possible, never a rich-text browser editor: such editors can fail to select the full document, persist bad drafts across reloads, and autosave or publish intermediate states when images upload. If images are embedded in the description, use the platform's native figure markup exactly as the editor produces it; non-native image markup may be dropped by the renderer even when the API accepts it.
4. **Re-fetch with an API GET and diff every field** against both the snapshot and the intended diff. Any mismatch beyond the intended change is a FAIL, including fields you did not touch.
5. **Check the live public page** against the API state: title, price, purchase button, description rendering, preview images loading, and the file offer. API state and rendered state can disagree; customers see the rendered page.
6. **Verify the download** where the platform allows a test purchase or preview download: correct file, correct version, opens without corruption, contents match the listing's claims.
7. **Record the result:** date, change made, snapshot location, diff result, live-page result, pass or fail. Keep records with the product's working files.

## Field checklist

| Field | Verify |
|---|---|
| Name | Exact intended title, no truncation or duplication |
| Price | Exact amount and currency, in cents via API and rendered on page |
| Description | Hash matches approved copy; rendering intact; no duplicated blocks |
| Embedded images | Native figure markup; every image loads; no broken or blob references |
| Previews / cover | Correct files, correct order, load at full size |
| Download file | Name, size, and version match the listing's stated version |
| Claims | Every claim in the text is the approved, verified wording |
| Refund info | Terms present and unchanged unless intentionally edited |
| Links | Every link resolves to the intended destination |
| Tags | Intended set, no accidental additions or losses |

## Outputs

- Pre-change snapshot (rollback source) and post-change snapshot.
- A diff report: intended change confirmed, no unintended changes.
- Live-page verification result.
- A pass/fail record with date and change description.

## Quality gates

- [ ] Snapshot taken before the change, not reconstructed after.
- [ ] Exactly one change made in this pass.
- [ ] Post-change API diff shows only the intended change.
- [ ] Live public page matches API state on every field in the checklist.
- [ ] Listing version and download file version agree.
- [ ] All description images and links load and resolve.
- [ ] Result recorded before the change is announced.

## Failure modes & fixes

- **Editor duplicated the description.** A failed select-all followed by typing adds a copy instead of replacing. Restore from the snapshot via API, then re-apply the single intended change via API.
- **Image upload published a bad draft.** Autosave on upload can push whatever draft state exists. Snapshot first, fix via API, and re-run the full diff.
- **API accepts image markup that does not render.** Use the native figure format the editor itself produces, byte for byte, and confirm on the live page.
- **Price changed in cents unexpectedly.** Compare cents, not display strings; rounding and currency conversion hide in display formatting.
- **Version mismatch between listing and file.** Stop, align the file or the listing text, and re-verify the download before announcing.
- **Unintended field drift.** Restore the drifted field from the snapshot, then investigate what touched it before retrying.

## Stop conditions

- Any single FAIL means stop. Do not announce the change until the mismatch is resolved and the regression passes clean.
- A version mismatch between listing and download equals stop and resolve first.
- If API access fails, do not fall back to blind editor edits; restore access or limit yourself to read-only live-page checks and report the limitation.

## Generic example

Change: update the description's refund paragraph. Snapshot taken (price in cents, description hash, file name and size, tags, previews). Intended diff stated. Edit applied via API with native figure markup preserved. Re-fetch diff shows only the refund paragraph changed; price, file, tags, and previews identical. Live page renders the new paragraph, images load, purchase button shows the correct price. Record filed as PASS, then the change is announced.
