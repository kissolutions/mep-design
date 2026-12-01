---
title: M3-B Lighting Subzone Detection, CSV Review and Markup v0.1
page_type: playbook
page_status: draft
domain_primary: mep-design
ai_role: prescriptive_standard
published: true
tags: [lighting, subzone, M3, CSV, PDF, daylight]
---

**Framework proposal U (2026-10-18):** The M1/M2 `source.drawing_anchor` is defined here as **top-left PDF-page coordinates in points** (PyMuPDF-style), and the derived subzone manifest explicitly declares `anchor_origin: top_left`. The PDF overlay converts Y to native bottom-left PDF user space using the **actual page height** (`pdf_y = page_height - y_top`). Only manifests explicitly marked `bottom_left` bypass the conversion. Verify original source document page dimensions/rotation/crop alignment as part of PDF reconciliation. Owner CSV `full_room_name` displays the full `name` first followed by `(room_number)`, e.g., `1100 Conference (11.002)`; grouping/sorting is by immutable `space_id` to prevent repeated room numbers from interleaving suites. No M1/M2 model-schema migration is required.

# M3-B Lighting Subzone Detection, CSV Review and Markup v0.1

Follow [Lighting Subzone Detection and Extraction](lighting-subzone-detection-extraction-v0.1.md) and [M3 Source Readiness](m3-source-readiness-v0.1.md). This page defines the MEP companion, review, and output contract.

## Inputs and readiness

Load the accepted M1 Space registry and M2 immutable Light Point IDs/anchors/source revisions. For source-design reconciliation, check for the electrical lighting plan and request it if missing. Review the available evidence for original circuit/home-run paths, adjacent dimmer/switch symbols, multi-location switching, lowercase switch-to-fixture tags, keyed notes and control legends. Keep physical circuits distinct from switched zones. Do not invent flags from fixture spacing alone. Run reviewed code and daylight screening even if the source indicates no subzones. A **true no-flags/no-independent-control** room uses `single_zone_candidate` and never enters detailed per-Light Point subzone CSV. The presence of only an electrical lighting plan satisfies the availability gate; unrelated architectural sheets are requested only for a specific missing need.

Detection records `SZ-01` through `SZ-07` carry LOW/MEDIUM/HIGH/VERIFIED confidence and status. The owner-discussion CSV contains active below-HIGH or unresolved findings, appropriate for agent-facilitated Teams review. Use supervised agent/manual extraction for PDF symbols and circuiting.

## Companion contract

Use [versioned JSON Schema](../../schemas/subzone-review-v0.1.schema.json) with arrays `spaces[]`, `detection_findings[]`, `daylight_areas[]`, `assignments[]` and `acceptance`. Maintain the companion separately from canonical Space and fixture records. Its `daylight_areas[]` documents independent areas and affected lights, not nested lighting-tree children. New daylight data can be supplied in a later review; recompute only affected Space memberships and endpoint sequence dependencies.

For each flagged room, produce exactly one row for each accepted Light Point. The owner-facing CSV includes immutable `space_id`, full room name, immutable `light_id`, light display label, fixture type, editable `subzone_label`, derived stable `zone_id`, basis, confidence, original source group/evidence and owner comment. Labels are **sequential lowercase a,b,c...** per room and are not copied blindly from the MEP's source switch letters. Owner should change **only** `subzone_label` and `owner_comment`. `Unzoned` is a temporary scratch value encoded as null label and zone ID in JSON, never a real zone or approved SEQ endpoint. Single-zone rooms have no new subzone annotation.

## Run a review

Prepare these deliverables from the source model and the revisioned subzone register.

- `subzone_owner_review.csv` — editable per-Light Point room-sorted owner register
- `subzone_detection.csv` — detection flags, status, confidence, source evidence
- `subzone_owner_discussion.csv` — active uncertainty and contradictions for focused owner review
- `subzone_label_annotations.json` — separate label annotations and structured `Subzone: a` comment updates for PDF review
- `subzone_report.json` — acceptance readiness, unresolved scratch count, model/revision identity

Record source and review revisions together with the delivery. This playbook can be applied through supervised review or with project tooling that implements and verifies the same rules.

## CSV-only correction cycle

Owner edits `subzone_owner_review.csv`, changing only the selected lowercase label and comment. Reconcile the return against the original revisioned register. Verify unchanged immutable Light Point ID, Space, fixture mark and row cardinality. Look up stable zone IDs, reset review acceptance, and issue the updated register, affected-sequence report and revised derived annotations. Review and repeat, then explicitly obtain an owner acceptance decision and update the register to `accepted` at the current review revision. Daylight additions can enter at any stage and use this same cycle.

## Accepted hierarchy rebuild

Require all affected lights assigned, a resolved source/code/daylight screen, owner decision confirmation and disposition of uncertain and contradictory findings. Publish the proposed accepted zone tree and a reviewed model revision. Only flagged or reprocessed rooms receive derived parent/leaf zones. Fast-path rooms retain their existing whole-room direction. Preserve the source M2 revision and existing zone IDs outside affected Spaces. Reconcile any existing electrical or control assignment that depends on changed groups before updating design outputs.

Stable internal zone IDs survive display-label edits. Reprocessing reopens only affected sequence decisions. Name the affected Spaces in the review report.

## Add labels to existing accepted Light Point PDF

Use `pdf_page_map.json` to link stable drawing-page IDs to **zero-based page indices** (example: `{"PG1":0}`). Add separate editable PDF FreeText annotations next to existing Light Point anchors, preserving their identity and position. Where the original PDF annotation's `/NM` matches the extracted `source_annotation_id`, update the `Subzone: a` field in its comments and retain unrelated comments. List missing original IDs for reconciliation. Regenerate from the original accepted PDF on each revision. Use the [live label profile](live-freetext-form-h.md) and verify appearance, editing and saved readback in the intended viewer.

## M3-C dependency

Resolve scratch Light Points and obtain subzone acceptance before assigning sequences to independently controlled groups. Carry one active sequence per endpoint. Parent zones carry aggregate coordination, with no direct sequence assignment. Late daylight or source changes reopen only the affected sequence verifications.

The MEP playbook and JSON Schema carry the review procedure and record shape. PDF generation, CSV import and accepted hierarchy reconstruction require supervised review or a verified tool for the project's model. Use the [manifest exchange](../interfaces/lighting-manifest-exchange.md) for accepted zones, independent daylight areas, placement evidence and QC/COMcheck inputs.

Owner: KIS Solutions, October 2026.
