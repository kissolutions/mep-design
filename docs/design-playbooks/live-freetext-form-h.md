---
title: "Live FreeText Form H"
page_type: playbook
page_status: draft
confidence_level: medium
domain_primary: mep-design
ai_role: prescriptive_standard
invocation_triggers:
  systems_present: [lighting]
decision_axes: [live_annotation_style, viewer_interoperability, publication_revision]
related_pages:
  - "intake-review-packages.md"
  - "visual-spatial-extraction.md"
---

# Live FreeText Form H

Revision: 2026-11-01. Owner-selected form H supersedes the initial Proposal FT
rules and intermediate test variants. The specification carries forward the owner-selected intake PDF profile. Owner-reported viewer results describe the tested files and workflow.

## Supported editing workflow

**Bluebeam is the editing tool. Foxit is view-only.** A file saved by Foxit
must be normalized into a new revision before further Bluebeam editing.
Foxit can rewrite appearances even for labels that were not moved. Do not
assume that only labels deliberately edited need attention.

The owner accepted form H after Bluebeam/Foxit comparison. Foxit may lay out
multi-line labels with different padding/leading and clip their final line.
That viewer difference is accepted for this Bluebeam editing workflow; it is
not fixed or universally certified by the implementation. Alternative J/K
multi-line/single-line forms were withdrawn, not adopted as new defaults.

## Generated and normalized live label contract

Apply this profile to live Light Point IDs, type marks, room text and generated intake legend text. Ordinary schedules and flattened references are page content. Preserve the live source for revisions.

- Text is **4 pt**. The user-visible **1.00 margin** is represented by
  `margin:1pt` in `/DS`, not `/RD`.
- `/DS`: `font: Helvetica 4pt; text-align:left; margin:1pt;
  line-height:4.6pt; color:#RRGGBB`. Supported standard-font variants may
  retain their family. Family-before-size matches the owner-tested final
  form; the earlier assertion that it was intrinsically invalid is withdrawn.
- `/DA` and appearance text use matching 4 pt font and byte-equivalent RGB.
  For byte k, encode a component as `(k + 0.25)/255`, clamped to 1 for k=255,
  at sufficient precision. Truncating and rounding readers recover the same
  hex byte. This explicitly permits that small interior encoding offset.
- **No `/RD` and no generated `/RC`.** Owner read-back showed Bluebeam stores
  the margin in `/DS`, can inset/shrink a box by `/RD`, then removes `/RD`.
  Bluebeam can add its own `/RC` when it saves; normalize before publishing a
  generated-profile revision rather than treating viewer metadata as a new
  framework writer convention.
- Explicit normal appearance: **`/BBox` equals the annotation `/Rect`** in
  page coordinates, without a placement `/Matrix`. The checker accepts an
  explicit identity matrix. A legal local-coordinate appearance may fail this
  Bluebeam-specific workflow profile; it is not declared invalid PDF.
- Compute box width from the maximum line's standard AFM advance plus
  `2*(margin+1)+1.5` pt. Height is `line_count*4.6+2*(margin+1)-0.6` pt.
  Text origin x is left+margin+1; first baseline is
  top-(margin+1)-0.776*font_size. Later baselines use 4.6 pt leading.
- Preserve accepted physical anchors independently of label-box layout.
  Normalization preserves each label's current top-left, `/NM`, `/Contents`,
  Subject and layer membership. Its width/height and appearance can change.
  Do not promise byte-identical `/Rect` or `/AP` as the initial FT patch did.

Use standard-font advance metrics for box dimensions. Unmapped/custom fonts, unencodable glyphs, rotated text and callouts require explicit review.

## Diagnosis and evidence boundary

The earlier limited test suggested zero margins triggered restyling. Later
owner tests/read-back found inconsistent `/DA`, `/DS` and saved appearances,
missing CSS margin, wrapping, color truncation, and the Foxit-to-Bluebeam
appearance-coordinate interaction. **The margin-only causal explanation is
superseded.** Keep the owner's initial observation as history, not a current
implementation diagnosis.

Owner-reported results: the corrected form opened/moved acceptably in
Bluebeam; single-line labels retained size/color in Foxit; Foxit multi-line
leading/padding differed; Foxit-saved local-BBox appearances subsequently
jumped on individual Bluebeam moves. Normalized form H opened acceptably.
These are scoped field observations, not reproduction by the maintaining
agent. Acrobat behavior was not established and is not claimed.

## Saved-file verification and revision

Check every FreeText on the declared live plan pages for the specified font, size, margins, leading, appearance, positions and identities. Verify legibility and box sizing with representative edits, two moves, save and reopen in the intended editor. Check marker and label positions independently. Keep live and flattened publication checks tied to their own artifact revisions.

Where normalization is needed, work in a new revision. Apply the profile to the intended plan pages, preserve unrelated content, and record normalized and unsupported labels. Confirm IDs, contents, layers, source positions and anchors against the prior revision. Review unsupported fonts, text, callouts, rotations, missing access or saved appearance fields. Restore a jumped label from a recorded earlier position under its persistent identity and record the source of the correction.

This page specifies the PDF profile and review evidence. Apply it with verified authoring and readback tooling on the project.
