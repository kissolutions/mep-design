---
title: PDF Room Identification and Markup v0.1
process_id: PROC-MEP-PDF-ROOM-MARKUP
version: "0.1"
page_type: playbook
page_status: draft
domain_primary: mep-design
ai_role: prescriptive_standard
decision_axes: [space_inventory, boundary_trace, area_basis, owner_review]
related_pages:
  - room-manifest-v0.1.md
  - revit-space-intake-v0.1.md
---

# PDF room identification and markup

Invoke at I2 for drawing-governed areas. These rules establish room identity, boundary evidence and the basis for measured areas. The Revit route uses the IFC export of the Rooms identified in the model. Issue a [Room Manifest](room-manifest-v0.1.md), a live boundary review PDF, an annotation register and a discrepancy list.

## Source preparation

- Start from the architectural floor or dimension plan. Register exact sheet, applicable view and revision. Consult the architectural RCP, finish/flooring plans, door schedules, wall-type details, sections and relevant MEP plans for specific discrepancies. Record conflicting names, numbers, locations and boundary information with both locators. Architectural plans govern room identity and boundaries, with RCP/electrical views as comparison evidence. Without the architectural starting plan, document the limitation and keep the affected inventory provisional.
- Inspect the entire rendered scope at an overview and use targeted crops to interpret dense or ambiguous places. Text and vectors aid extraction. Confirm coverage of enlarged versus overall views and reconcilable disciplines/revisions. Verify registration against distributed architectural features before transferring geometry between views. Retain both frames and original versus transformed coordinates. Then recheck each transferred Space against the actual source objects and covered area.
- Investigate substantial hatching or shading against scope notes, legends and owner evidence. Record the region and disposition. Confirmed exclusion can be shown as context with a scope note. Retain undecided areas as open. An absent room tag, door or light symbol alone does not establish exclusion or use.

## Identify and draw Spaces

Give every tagged room, untagged bounded pocket, circulation path, stair, service void and distinct open-use area an explicit association with a Space or a documented open finding. Preserve exact source tags. For untagged areas use a stable Space ID and neutral name/location, with unsupported source number and use left unknown. Draw a review footprint for every listed Space, or provide an ID-linked provisional outline/callout where the boundary cannot be determined.

| Condition | Identification and boundary rule |
| --- | --- |
| Enclosed room with a typical door | Follow the enclosing wall faces. Prefer the interior finished face for a drawing takeoff and record the convention. Close the footprint across the ordinary door opening on the wall line. Reconcile wall-face or area-basis conflicts in evidence. |
| Cased opening, short opposing walls or ambiguous open connection | Check adjoining views, details and finishes. Flag uncertain separation, wall height and boundary position. A short opening has no universal minimum length or aspect ratio. |
| Untagged three-sided door alcove | Include the accessible recess in the surrounding Space and note the doors served. Trace the walls that close the recess and inspect the other side before adopting the boundary. |
| Bounded pocket beyond an alcove wall | Inventory separately within scope even without a door, tag or fixture. Check whether the geometry depicts a pocket, wall thickness, a symbol or uncertain linework. Preserve a visible candidate and finding if unclear. Use source evidence or owner confirmation for a use such as chase or shaft. |
| Architecturally designated vestibule or other room | Preserve the source designation. The absorbed-alcove rule applies to untagged recesses. |
| Distinct corridor between walls or partitions | Trace the full passage, bends and connections. Propose a separate Space even when untagged, unlit or open at its ends. Record its endpoint basis and exact evidence. |
| Corridor with finish/material transition | Propose a tracking split at the transition and cite the finish-plan evidence. Mark approximate cuts and open ends as proposals. |
| Workstation aisle, small open recess or unpartitioned patch | Include it with the supported surrounding Space where architectural finish, ceiling and use evidence support continuity. Describe it and show it inside the footprint. Flag unclear association and uncovered floor area. |
| Named or distinct use in a larger enclosure | Use walls or partial walls, counters, finish/ceiling transitions, documented uses and traffic as evidence for a closed logical-boundary proposal. Use furniture as corroboration of observed activity. Resolve uncertain heights against wall legends, details or sections. Keep the parent context and review uncertain edges. |
| Stair, atrium, void or open-to-below | Preserve the architectural designations and occupied/served levels. A stair can be one Space across levels or separate documented level records. Associate openings with the occupied room below where supported and account for voids without adding occupied floor area. Preserve multiple footprints for one Space with unique annotation IDs. |

Separate wall-following geometry from proposed logical splits in the markup comments and legend. For corridor ends record whether the line follows a wall, a finish transition, an architectural use transition or an approximate open-area split. For open areas retain observed walls, doors served, finish/ceiling change and open edges as applicable. Unknown clues stay unknown. Fixture placement and electrical symbols may flag a membership discrepancy. Architectural evidence and reviewed logical divisions establish room boundaries.

Recheck circulation after the first boundary pass. Account for every passage directly against the source. Inspect behind absorbed alcoves again and check gaps, overlaps, missed pockets, stairs and sheet/level transitions. Flag unallocated area and parent/child overlaps. Exclude context parent outlines from totals when the same area is counted in subdivisions.

### Nested and irregular outlines

Preserve the source and accepted geometry separately from a PDF representation. A small visual inset can help distinguish the live outline from source linework. Keep it out of the area calculation. For an editable single-ring PDF polygon, prefer a reviewed finite-width notch to a supported outside edge for an enclosed stair, elevator, shaft or pocket. Record consumed wall strips and slivers. Where source evidence or the reviewed representation supports it, extend an open-to-below footprint to the wall. Preserve unsupported connections as findings. Avoid zero-width slits and retain genuine source holes and islands in the project geometry.

If an island cannot be represented with a supported notch, show the smaller Space independently over the whole host. Record nesting only when containment is supported on the same served level and registered frame. Use the smallest confirmed host. Equal-footprint, competing containment and unknown-frame cases require review. Use a distinct dashed outline and fill for nested Spaces, draw larger outlines first and keep all labels legible above the geometry. A whole host and a nested Space overlap for area accounting, so document which quantity the consumer uses. Preserve owner-returned geometry before proposing any new normalization.

## Capture area and verify scale

1. Capture explicit architectural square footage when the value, units and room association are clear. Record the exact locator, value, stated net/gross or other convention and `source_document` basis. Conflicts and ambiguous nearby labels remain findings. Dimensions such as `10 ft × 15 ft` are dimension evidence. A supported calculation or reviewed takeoff can establish an area with its own basis.
2. For drawing-based measurement use the applicable architectural floor/dimension view. Record an RCP fallback and its limited coverage where needed. Record the printed scale and exact view/locator and verify it against known dimensions. A resized, scanned, distorted or not-to-scale view needs verified calibration. Each detail view has its own scale.
3. If scale is suspect, use corroborating architectural dimensions and repeated features. For ceiling grid checks identify the actual ceiling type and confirmed module size from schedule, legend or owner evidence. Measure multiple full modules in both axes and several locations, distinguishing grid lines from decorative scoring. Use typical grid sizes only as diagnostic hypotheses. For a door plausibility check prefer scheduled or dimensioned leaf width and distinguish leaf, frame opening and clear passage. A presumed nominal door width alone cannot establish scale. Register the RCP to the floor plan before transferring any calibration. Different scale factors by axis require resolution.
4. Retain the checked spans, scale, area computation, boundary convention, evidence and decision. Preserve the architect-labeled, polygon check, independently measured and load-model quantities separately. A markup check area is for review. Promote a number to a consumer's approved measurement only after reviewing its boundary, scale, convention and required evidence.
5. Use sufficient precision for the downstream decision. If uncertainty could change an applicable area threshold, remeasure against the actual provision and unrounded value using the relevant boundary and convention. Record the estimate, rule/threshold, refined method and result. Keep display offsets, notches and duplicated parent/nested areas out of the engineering quantity basis.

## Deliver and reconcile editable review

- Use live closed Polygon annotations for active boundaries, including rectangles. Retain `/Vertices`, a visible outline and interior fill/opacity. Keep one active primary footprint per contiguous area. Preserve superseded outlines in earlier revisions. Distinguish provisional and nested geometry. Keep the active working PDF editable. Use a legible review schedule with Space ID, source tag/name, level, area/basis and pertinent notes. A note identifies displayed check areas and any notch, nesting or other area convention that affects their interpretation.
- Record a unique persistent annotation ID (`/NM`) for each outline and map it to Space ID, final 1-based PDF page/view and revision. Record any nested host association. Use Subject for the exact source label or clearly proposed name, Comments for Space ID, boundary kind, clues, source/scale and review notes, and author metadata for the actual author. Give each outline of a multi-view/level Space a unique annotation ID and the same Space link. Check the actual saved metadata. Use separately linked live text labels for untagged candidates, obscured labels and duplicate names where needed.
- Owner-first markup and agent-generated first passes both enter the same review. Render the saved result and confirm visible coverage, legibility, live boundaries and ID/vertex readback. Test the workflow with an actual edited boundary returned by the reviewer. Verify that each applicable plan page has the expected live geometry and that its IDs match the register. Use the actual boundary vertices for area checks. A legacy rectangle bounding box may include border padding. Test a representative edit, scale/units, quantity recalculation and readback before adopting native area-measurement annotations in the intended editor.
- On return, reconcile by persistent annotation ID plus Space ID and frame. A moved label changes display location. Reshaped vertices change the candidate boundary. A missing, copied or new annotation, or a changed label or page frame, enters reconciliation before changing room identity or scope. Verify any changed crop, rotation, units or coordinate frame before combining geometry. Preserve prior accepted outlines and owner decisions in revision history. Recalculate affected quantities from the accepted geometry and verified scale.

## Independent verification and acceptance

Make an independent source-first room-list and circulation pass and compare against the markup and register. Check every relevant floor, passage and alcove/pocket, source label, level, scope disposition, frame and actual boundary. Reconcile omissions, duplicates, unknown uses, unsupported boundaries and conflicting source quantities with evidence. Review cause for omissions and record undetermined when appropriate. Carry findings into the project record with affected IDs, source location, decision, consequence and status. Obtain scope-specific human acceptance of the reviewed identities, geometry and area bases. Keep open findings visible for downstream consumers.

The PDF identification rules come from [Architectural Space Intake](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/design-playbooks/architectural-space-intake.md), [Phase 1 intake map](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/design-playbooks/phase-1-intake-process-map-v0.2.md), [M1/M2 geometry review](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/design-playbooks/m1-m2-beta-review.md), and [Space Intake Reconciliation](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/validation/space-intake-reconciliation.md).
