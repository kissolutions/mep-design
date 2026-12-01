---
title: MEP Design Discipline Handoffs
page_type: reference
page_status: draft
---

# Discipline handoffs

Pin producer, source and output revisions, scope, units and review status. Include unresolved findings and the effect on the consumer. Record the revision actually used on receipt.

## Rooms to disciplines

I2 delivers the accepted room set and the OIL ROOM MANIFEST to electrical and mechanical. Carry the model or sheet references, room IDs, level, area basis, reviewed geometry and separate room and ceiling height evidence. For a Revit load-model handoff, compare room count, area basis and available volume against the gbXML import into the load tool. Log differences and affected rooms.

## Lighting to native plans, QC and COMcheck

Use the [lighting manifest exchange](lighting-manifest-exchange.md) for the current room and zone revisions, fixture associations, QC views and COMcheck adapter inputs.

1. **I3–I5.** Establish the project code basis in OIL, classify spaces with review and draw the code-driven daylight, occupancy and time-switch subzones before fixture design. Set preliminary device requirements. Use the [zone and subzone procedure](../design-playbooks/processes/lighting-zone-manifest-v0.1.md) and allow reviewed multi-room zones.
2. **I6–I8.** Bring in fixture types and watts from the reviewed SCHED LIGHTING basis. Use the selected instance source to associate fixtures to registered subzones. Generate the I7 PDF markup for working review and calculate the applicable checks. Repeat I4–I8 until the affected zone decisions are accepted.
3. **I9–I11.** Use applicable source device positions and review fallback placements. Place controls on CAD or Revit plans with zone and device identities. Keep the designer's narratives tied to the same room and zone records. After every lighting revision, return the affected scope to I5 and update the dependent checks, positions and narratives. Validate the current CAD/Revit design from final PDF printouts at I11.
4. **I12.** Pass the reviewed OIL COMCHECK information, room classification and area basis, fixture counts and wattage, and accepted control inputs to the existing COMcheck project automation. Confirm the actual tool input mapping on a pilot. Record the generated project revision and any open inputs.

| Workflow | Governing fixture instance source | Evidence to retain |
| --- | --- | --- |
| Small, PDF-based design | LV-style Light Point manifest from a reviewed PDF takeoff | Stable fixture points and sheet/registration evidence |
| 2D CAD | Fixture block instances in DXF | Block/type mapping, source revision and registered subzone membership |
| Full Revit | Native lighting fixture families | Family/type and instance identities, model revision and spatial membership |

All three feed the same per-subzone counts and wattage checks. Resolve duplicate view coverage and ambiguous boundary membership before relying on totals. Generate Mermaid subzone diagrams from the zone manifest. Native CAD or Revit files carry the final design. PDF markups and printouts serve working review and QC.

## Equipment to mechanical

E1–E4 develop SCHED ED from IFC or DXF evidence, the project lead's go-by and sourced equipment datasheets. Use the current schedule's heat-load calculations and record the input revisions and any assumptions or unresolved rows. The detailed equipment heat-load rules are pending.

At E5 notify mechanical that the heat-load revision is available through the project's authorized channel. Include the schedule path/revision, included rooms and equipment, units and load basis, evidence gaps, and changes since the last handoff. The mechanical recipient records the revision used in the load model. At E6 archive the finalized schedule snapshot and identify its relationship to the E5 handoff. Reissue the affected handoff if the heat-load basis changes.
