---
title: MEP Room Manifest v0.1
process_id: PROC-MEP-ROOM-MANIFEST
version: "0.1"
page_type: playbook
page_status: draft
domain_primary: mep-design
ai_role: prescriptive_standard
decision_axes: [room_identity, source_precedence, scope, area_basis]
---

# Room manifest

Invoke at I2 and on changes to sources, room boundaries, scope or identity. The room inventory feeds mechanical, lighting design and code review from the same stable Space IDs. Energy-code classification follows at I3–I5.

## Intake and review

1. Register the current architectural floor/dimension plans, RCP, electrical lighting sheets, schedules and other relevant views. For each area designate the governing source and its revision. Use the [Revit process](revit-space-intake-v0.1.md) where a reviewed IFC room export is available. Otherwise use architectural plan markups. Adjacent mixed-source areas need a reviewed seam in a declared frame.
2. Inventory tagged and untagged rooms, circulation, stairs, open areas and service voids. Confirm scope and shaded areas with evidence. Use stable Space IDs. Keep source room number nullable and preserve the exact architectural label separately from a provisional display description. Reconcile RCP/electrical labels and enlarged/overall coverage without counting the same room twice. Account for open-to-below areas by the served level and use a separate Space only when the evidence supports it.
3. For PDF takeoff, render and inspect the full scope, then create closed live polygons for human review with persistent annotation IDs. Keep annotated geometry and original sheet coordinates. Record units, origin, orientation, view/revision, the applicable scale and registration checks. Revit intake retains source IFC identity, raw loops and its own origin, units and coordinate frames. A Revit verification overlay uses the registered source sheet for comparison.
4. Preserve architectural labeled area, TRACE/gbXML area and independently measured or verified area as separate source observations. Select the area for the applicable consumer and record its basis, evidence and units. A TRACE area needs an explicit review for lighting allowance use. Preserve room height separately from evidenced ceiling height. Preserve holes and revised boundaries in the project room geometry, with review findings where geometry is unresolved.
5. Perform a separate room completeness pass starting from the registered source. Check omissions, duplicate IDs and footprints, independent circulation, served levels, registration and area discrepancies. Reconcile owner edits to the designated room records and protect prior accepted revisions by scope. Cite the reviewer and decision for the accepted revision.
6. Record the OIL Room Manifest and governing geometry revision. I3–I5 add classification and control review. Keep architectural use, building-code type/group, energy-code activity and COMcheck activity mapping distinct. Project code and amendment decisions belong to the project code basis.

## Outputs

- OIL Room Manifest with a stable Space ID, source number/label, served floor, scope, area and basis, evidence and review status for each record. An inventory-only service space keeps its source and disposition and receives an independent code review if its scope changes.
- Revisioned footprints and frame registration by Space ID. Retain drawing anchors and the annotation-ID crosswalk or Revit GUID in the project geometry records.
- Open findings for unverified areas, scope, classification or conflicts. Preserve previously issued room/COMcheck IDs and their dispositions.
- [Lighting manifest exchange](../../interfaces/lighting-manifest-exchange.md) for consumers. It accepts room inventory before fixture and zone work.

Source go-bys are [Architectural Space Intake](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/design-playbooks/architectural-space-intake.md) and [Space Context](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/ontology/canonical-model/space-context-v0.3.md).
