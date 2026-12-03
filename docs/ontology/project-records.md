---
title: MEP Design Project Records
page_type: reference
page_status: draft
---

# Project records

## Intake records and escalation

Use the [Project Information Intake procedure](../design-playbooks/processes/project-information-intake-v0.1.md) for initial sources and later changes. EDR CHARTER holds project context, SCOPES holds work boundaries, RECORDS holds typed durable statements and decisions, and ISSUES holds consequential findings and unresolved engineering concerns. Cite the originating file/revision and affected record IDs. Reuse existing records when information repeats.

An Issue can remain internal while source research, engineering checks or PE decisions resolve it. RFI REGISTER holds PE-authorized formal external questions or notifications. Record the originating Issue and authorization. Routine drafting corrections and every individual missing field do not require an RFI. Existing received RFIs remain source correspondence with their origin and status.

## Room intake records

Revit IFC and PDF intake converge on the same room record set and use the same existing Space schema. The [Revit route](../design-playbooks/processes/revit-space-intake-v0.1.md) extracts geometry and object references once the project lead has identified Rooms in the model and exported IFC. The [PDF route](../design-playbooks/processes/pdf-room-markup-v0.1.md) applies the architectural room-identification rules. Record which source governs each area and how mixed-source seams are reconciled. A Revit-area PDF overlay records visual verification. A PDF-governed area uses source markups and reconciliation as geometry evidence. Stable Space IDs survive source and display changes.

| Artifact | Role in the draft |
| --- | --- |
| Space | Canonical room identity and supported attributes using the existing [Space contract](../../schemas/space.schema.json). Light and zone reference lists can be empty before lighting work. |
| Accepted footprint | Served level and frame with the accepted geometry. Use `space_id`, `level`, `frame_id` and `vertices` for compatible single-ring review geometry. Retain full loops separately. |
| Room geometry companion | Proposed canonical home for fields outside the strict Space schema. Schema deferred until the IFC pilot. |
| EDR Room Manifest | Proposed derived spreadsheet view with one row per Space, subject to the [spreadsheet authority decision](../governance-and-doctrine/open-decisions.md#seven-revit-room-intake-decisions-from-tab-1) |
| Review evidence | Schedule match, sheet overlay, explicit exceptions and scope-limited acceptance pinned to the input and room record revisions |

The proposed companion uses the stable Space ID and stores source model and export revision, IFC GUID where applicable, room/category origin, name and number provenance, raw loops, registered frame and transform, area quantity and basis, Revit boundary location, room height, evidenced ceiling height and basis, and review evidence. Store supplemental fields in the companion to preserve the upstream Space contract. Retain a reviewed relationship for nested rooms and preserve raw geometry when a single ring cannot express it. The EDR view and lighting manifest exchange carry the fields needed by their consumers. The underlying Space records use the existing field definitions and [Space Context](canonical-model/space-context-v0.3.md).

## Fixture, zone and equipment records

- **Fixture type and instances.** Preserve schedule evidence and stable fixture identities. Record the governing PDF, DXF or Revit instance source per scope and pin the fixture schedule revision used for wattage.
- **Zones and subzones.** Keep stable zone IDs, Space memberships, parent/child relations, explicit control requirements, evidence and registered subzone geometry. Use the [zone and subzone review rules](../design-playbooks/processes/lighting-zone-manifest-v0.1.md) for reviewed multi-room zones and parent/child membership. Carry initial geometry without fixtures. Then associate fixture evidence for checks and connect devices through the zone/control relationships.
- **Equipment.** Preserve the source occurrence or family/block identity, tag, scope, quantity, datasheet references and schedule revision. Record electrical, plumbing and heat-load information with provenance. Use SCHED ED and its established calculations for the equipment heat-load basis.
- **Findings and decisions.** Record conflicting input values and revisions, affected records, downstream effect, responsible party, disposition and decision authority. Unknown values stay unresolved.

Use the [versioned lighting manifest exchange](../interfaces/lighting-manifest-exchange.md) to project these records for lighting QC and COMcheck.

See the [project data space](../engineering-data/project-data-space.md) for the working and accepted file inventory.
