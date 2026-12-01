---
title: MEP Lighting Zone and Subzone Manifests v0.1
process_id: PROC-MEP-LIGHTING-ZONES
version: "0.1"
page_type: playbook
page_status: draft
domain_primary: mep-design
ai_role: prescriptive_standard
decision_axes: [functional_grouping, daylight_geometry, fixture_membership, review]
---

# Lighting zone and subzone manifests

Invoke at I4–I5, add fixture evidence at I6, review at I7–I8, and repeat I5 onward for affected lighting changes. This is M3 Pass B. A functional zone corresponds to independent behavior. Daylight areas can intersect those functional zones.

## Code starting point and source intent

1. Carry the reviewed room revision and the [Room-to-Energy-Code Analysis](room-energy-code-analysis-v0.1.md). For each Space, record the applicable energy-code use and provisions, existing or source-specified controls, independent control requirements, daylight screening, and uncertainty or reviewer decisions. A true no-split room may start as a single-zone candidate once its screen is resolved. Capture occupancy, vacancy and partial-on as distinct behaviors, together with manual control, scheduling, bi-level and daylight where applicable. Keep applicable requirements and existing/selected fulfillment evidence separately.
2. Create stable functional zone IDs and explicit served Space IDs. Whole-room zones use one Space and can use the room name for display. Named zones may span rooms or levels where common operation and independent-control requirements are reviewed. Record the named exception and served level context. Open-office occupancy clusters can be child zones. Preserve independent child operation and parent common/manual or aggregate behavior. The parent derives its fixture membership and has zero direct fixtures. Each physical fixture has one primary Space and one functional leaf.
3. Draw required occupancy or independent-control geometry in the registered room frame. Store daylight areas separately with their own geometry, side/top basis, daylight screen and fixture membership; they can cross leaves and do not create duplicate physical load. Retain time-switch/override scope as applicable to functional zones. Keep preliminary control locations and geometry evidence distinct from verified device coverage and final placement. Geometry and findings are valid before any fixture design exists.

## Source screening and subzone review

Record [source readiness](../m3-source-readiness-v0.1.md) separately from completeness of controls intent. Use the full [detection and extraction procedure](../lighting-subzone-detection-extraction-v0.1.md) and [CSV and markup workflow](../m3-subzone-extraction-v0.1.md). Keep missing evidence and affected design conclusions provisional.

| Detection cue | Review |
| --- | --- |
| SZ-01 · controls at separate doors | Check multiway switching before proposing separate groups. |
| SZ-02 · adjacent switches/dimmers | Compare legend, labels and controlled fixture evidence. |
| SZ-03 · multiple circuits/home runs | Trace intent. Circuit count alone cannot establish separate zones. |
| SZ-04 · matching switch/fixture letters | Record original letters and reconcile controlled fixtures. |
| SZ-05 · control notes/details | Capture explicitly documented control groups and conditions. |
| SZ-06 · code-required independent areas | Record the edition, rule, calculation and zone/geometry basis. |
| SZ-07 · daylight response | Reconcile independent daylight extents and affected fixture IDs. |

Both geometry-first and source-fixture-first observations converge on one review. For flagged Spaces, keep one review row per Light Point with locked Space and Light Point IDs, exact fixture mark, candidate leaf label, source evidence and owner comment. Review label and comment edits against the original register revision. Use lowercase sequential display labels per flagged Space and retain stable zone IDs. Keep an unresolved point in the scratch `Unzoned` set until reviewed. A resolved single-zone Space needs no artificial child.

## Fixture and device evidence

4. Reconcile the fixture schedule and [Light Point Manifest](light-point-manifest-v0.1.md). Capture each physical fixture once from the accepted PDF Light Point, DXF block or native Revit family instance. Register repeated sheets and views and resolve duplicates. A quantity-only OIL takeoff remains usable for reviewed totals/controls when its assignments are supported. Give each reviewed group a stable ID and traceable basis. Split it when control or zone membership differs. Geometry-based checks and CAD placement use real registered coordinates.
5. Check served level, room, functional leaf, intersecting daylight areas, quantity, schedule watts and the actual control behavior. A circuit, home run or panel tag is source evidence. Use the behavior and scope to determine the functional assignment. Retain ambiguous/outside/boundary fixtures as findings for review. Record accepted decisions and regenerate the room, leaf-zone and daylight counts/watts, plus review markup. Summarize daylight loads per assessed area and handle overlaps without double counting the overall project.
6. Use zone and subzone IDs for CAD/Revit device placement and room-by-room controls narratives. Preserve device IDs and served zones, including shared controls. Place from source location evidence before proposing a fallback. Record anchor and native frame, named block/family or operation, reviewed control effect and placement basis. Validate from current plan printouts. A later design change reopens only the affected memberships, calculations, narratives, and placement.

## Outputs and review gate

Issue the zone manifest and subzone analysis with stable parent/leaf and daylight IDs, served Spaces, registered geometry, source/code/daylight findings, control behavior, fixture/leaf assignments, daylight membership, quantities and watts. Carry the in-scope acceptance decision and basis revisions. Check fixture-to-leaf membership independently from daylight membership and preserve unassigned items until they are accepted or explicitly held.

Use the [subzone review schema](../../../schemas/subzone-review-v0.1.schema.json) for the companion register and the [lighting manifest exchange](../../interfaces/lighting-manifest-exchange.md) for the approved memberships, documented findings and downstream QC data. Reopen affected membership and dependent sequence decisions when source, model, code or daylight evidence changes. Preserve the original M2 point identities and accepted evidence.
