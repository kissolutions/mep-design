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

1. Register the current architectural floor/dimension plans, RCP, electrical lighting sheets, schedules and other relevant views. For each area designate the governing source and its revision. For Revit scope, the project lead identifies and adds Rooms in the model before exporting IFC. Use the [Revit process](revit-space-intake-v0.1.md) to read room geometry and object references from that export. For drawing-governed scope use the [full PDF room identification and markup procedure](pdf-room-markup-v0.1.md). Adjacent mixed-source areas need a reviewed seam in a declared frame.
2. Inventory tagged and untagged rooms, circulation, stairs, open areas and service voids. Confirm scope and shaded areas with evidence. Use stable Space IDs. Keep source room number nullable and preserve the exact architectural label separately from a provisional display description. Reconcile RCP/electrical labels and enlarged/overall coverage without counting the same room twice. Account for open-to-below areas by the served level and use a separate Space only when the evidence supports it.
3. For the PDF route apply the [room boundary rules](pdf-room-markup-v0.1.md#identify-and-draw-spaces) for corridors, doors, alcoves, pockets, odd/open areas, stairs and voids. Retain editable polygons, original sheet coordinates and the annotation-ID crosswalk. For the Revit route retain source IFC identity, raw loops, origin, units and coordinate frames. Use registered sheets when checking the IFC overlay.
4. Preserve architectural labeled area, TRACE/gbXML area and independently measured or verified area as separate source observations. Select the area for the applicable consumer and record its basis, evidence and units. A TRACE area needs an explicit review for lighting allowance use. Preserve room height separately from evidenced ceiling height. Preserve holes and revised boundaries in the project room geometry, with review findings where geometry is unresolved.
5. Perform a separate room completeness pass starting from the registered source. Check omissions, duplicate IDs and footprints, independent circulation, served levels, registration and area discrepancies. Reconcile owner edits to the designated room records and protect prior accepted revisions by scope. Cite the reviewer and decision for the accepted revision.
6. Record the OIL Room Manifest and governing geometry revision. I3–I5 add classification and control review. Keep architectural use, building-code type/group, energy-code activity and COMcheck activity mapping distinct. Project code and amendment decisions belong to the project code basis.

## Outputs

- OIL Room Manifest with a stable Space ID, source number/label, served floor, scope, area and basis, evidence and review status for each record. Reuse the [existing Space schema](../../ontology/project-records.md#room-intake-records) for the underlying Space records. An inventory-only service space keeps its source and disposition and receives an independent code review if its scope changes.
- Revisioned footprints and frame registration by Space ID. Retain drawing anchors and the annotation-ID crosswalk or Revit GUID in the project geometry records.
- Open findings for unverified areas, scope, classification or conflicts. Preserve previously issued room/COMcheck IDs and their dispositions.
- [Lighting manifest exchange](../../interfaces/lighting-manifest-exchange.md) for consumers. It accepts room inventory before fixture and zone work.

Follow [Architectural Space Intake](../architectural-space-intake.md) for the complete PDF source, geometry and owner-return rules and [Space Context](../../ontology/canonical-model/space-context-v0.3.md) for the shared record semantics.
