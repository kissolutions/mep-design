---
title: MEP Light Point Manifest v0.1
process_id: PROC-MEP-LIGHT-POINTS
version: "0.1"
page_type: playbook
page_status: draft
domain_primary: mep-design
ai_role: prescriptive_standard
decision_axes: [occurrence_identity, room_membership, takeoff_reconciliation]
---

# Light Point manifest

This is the MEP producer for LV M1 light-point observation and naming and LV M2 fixture reconciliation. Invoke the observation pass alongside room intake and reconcile the fixture takeoff at I6. Input may be PDF lights, DXF block instances or native Revit fixtures.

## Observe and name · LV M1

1. Register the governing lighting/RCP views, legends and revisions. Render the applicable sheets for a PDF takeoff. Identify provisional occurrences and their anchors before or during room extraction. Retain source observation IDs and unresolved symbol/assembly interpretations. Overall and enlarged views can show the same occurrence.
2. After establishing Space IDs, visually reconcile each point against the governing footprint and served level. The individual anchor and source correspondence govern spatial checks. Preserve independently editable anchor and display label where a review PDF is used. Use persistent annotation-to-observation/Light Point mappings on PDF return.
3. For fresh labeling, visit rooms upper left to lower right by rows in the reviewed upright view, then visit points in each room in the same row order. Continue a single project-wide sequence across rooms, floors and fixture types. Retain an immutable internal ID independently of the Light Point name and source fixture mark. Use the Light Point name as the default display label. Record an owner decision for a different display label or a coordinated renumbering.
4. Review counts, arrangement and point correspondence per Space, including zero-light rooms and provisional findings. The review distinguishes approval of inventory, labels and anchors from approval of fixture quantities or types.

## Reconcile the fixture takeoff · LV M2

1. Read the approved/provisional observation-to-Light Point map. Transcribe and register the source lighting schedule before committing detailed quantities. Preserve exact source marks/suffixes, descriptions, assembly or section notes, wattage and source references. Keep original schedule watts and selected connected watts traceable separately.
2. Attach the fixture facts to existing Light Point IDs. Reconcile symbols and continuous runs against assembly/section and circuit-connection evidence. One observed symbol or run can differ from the final number of physical fixtures. Preserve observation IDs and review any split, merge or holdout. Keep accepted display names, including when type or geometry changes.
3. Independently reconcile type counts, each served Space/level, source layout, schedule/mark conflicts and exclusions. Keep source switching and emergency observations for the zone and code reviews.
4. Issue the Light Point manifest with stable ID, observation/native and source locators, name, display label, Space, served level, frame/anchor, fixture mark/type, quantity basis, review decision and findings. Publish derived room/type counts and the reconciled source fixture schedule. An approved quantity-only OIL group can serve quantitative consumers when all instances share the group's reviewed basis. Retain that group as count evidence without manufacturing geometry or individual IDs.

## Sources

[LV Phase 1 intake map](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/design-playbooks/phase-1-intake-process-map-v0.2.md) · [LV M2 fixture scheduling and identity](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/design-playbooks/m2-fixture-numbering.md) · [Linear fixture takeoff](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/design-playbooks/m2-linear-fixture-extraction.md) · [Lighting manifest exchange](../../interfaces/lighting-manifest-exchange.md)
