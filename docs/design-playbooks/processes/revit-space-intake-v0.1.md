---
title: Revit-Based Space Intake v0.1
process_id: PROC-REVIT-SPACE-INTAKE
version: "0.1"
page_type: playbook
page_status: draft
confidence_level: low
domain_primary: mep-design
ai_role: prescriptive_standard
invocation_triggers:
  uncertainty_flags: [revit_room_intake, changed_room_geometry, changed_ifc_export]
decision_axes: [room_geometry, source_identity, acceptance_preservation]
related_pages:
  - ../mep-design-lifecycle.md
  - room-manifest-v0.1.md
  - ../architectural-space-intake.md
  - ../../ontology/canonical-model/space-context-v0.3.md
  - ../../ontology/project-records.md
  - ../../governance-and-doctrine/open-decisions.md
---

# Revit-based space intake

**Proposed process** · `PROC-REVIT-SPACE-INTAKE` v0.1. The project lead identifies, adds or verifies Rooms in Revit at S5. After reviewing the Rooms in the model, the project lead exports IFC at S7 for room geometry and object references. Use that export at I2 and repeat intake when the governing export or Room setup changes. The procedure is awaiting its first real IFC pilot. This is the IFC counterpart to [Architectural Space Intake](../architectural-space-intake.md). Both routes supply the same [Space record](../../../schemas/space.schema.json) to the Room Manifest. The [lifecycle](../mep-design-lifecycle.md) governs project startup.

## Inputs and provenance

| Input | Record |
| --- | --- |
| Revit 2026 model with reviewed Rooms or Spaces | Model filename/revision, modeled category, phase, source discipline and whether the area was architect-modeled or added by KIS |
| Working IFC | Export date, producing model/source ID, IFC schema, file size, units, level mapping, phase and export settings |
| Independent room or space schedule | Schedule revision and scope, including rows flagged unplaced, unenclosed or redundant |
| Plan, RCP, section and elevation PDFs as available | Sheet IDs and revisions for visual reconciliation and any ceiling-height evidence |
| Project scope and levels | Governing geometry source per area, explicit exclusions and any seams between Revit and PDF intake |

For the pilot, trial base quantities, schedule properties and saving stored IFC GUIDs in the producing model. Export the selected room or space category per scope and track linked-model exports independently. Record the Revit area boundary location, space boundary setting and room-volume option. Capture the actual settings and resulting IFC contents. The production export profile is an [open decision](../../governance-and-doctrine/open-decisions.md#ifc-export-setups).

## Method

1. Preflight IFC schema, units, level mapping, available `IfcSpace` elements and source/model lineage. Record missing or ambiguous input.
2. Extract GUID, number, name, level, footprint loops and quantities for each candidate. Retain original values and units. Track which names and numbers were modeled or transcribed.
3. Convert the footprint to a named frame for each served level. Record origin, axes or transform, units and source placement. Preserve the raw outer and inner rings. Invalid rings, disjoint pieces, holes and nested rooms require explicit disposition. A proposed notch or `nested_in` relationship requires review and preserves the original loops.
4. Reconcile each placed space to the independent schedule by identity, level and area. Inventory unplaced, unenclosed and redundant schedule rows as findings or exclusions with reasons. Retain raw area and its basis. Establish a tolerance from the pilot before using a numeric acceptance threshold.
5. Overlay room geometry on the applicable registered sheets and inspect each level for geometry, labels, gaps, corridors, shafts, voids and overlaps. Record registration evidence and the checked extent.
6. Compare to the last accepted revision, including added, removed and changed GUIDs. Preserve stable Space IDs by reviewed mapping. Replaced or missing GUIDs require a finding and an explicit disposition before mapping or retirement.
7. Present candidate records and evidence for human review. Reconcile corrections in the producing model or designated room record, as directed, and record acceptance against a named source and output revision for the reviewed scope.
8. Publish the accepted work products to the project data space. Carry open areas and their downstream effect, and hand off the accepted revision at M3.

## Parse and map a representative IFC

Use an IFC-capable reader for the actual file schema. First inspect a small export from one level against the Revit room schedule and plan. Select ordinary Rooms plus a representative corridor, open-to-below condition or nested/irregular Space where present. Record which fields and representations are actually available in that export.

| Parse step | What to inspect and retain |
| --- | --- |
| Enumerate room objects | List in-scope `IfcSpace` objects and their `GlobalId`, source model/export, name attributes, available properties and representation identifiers. Reconcile the object list with the schedule. Resolve which source Room category was exported when model Rooms and mechanical Spaces both exist. |
| Establish identity and served level | Trace spatial decomposition to the appropriate building and storey. Resolve the served floor with the Revit schedule and plan where the IFC relationship is missing, uncertain or spans multiple levels. Map source model lineage and `GlobalId` to the existing Space ID. Record old/new identifiers if re-export recreates a Space. |
| Parse source labels | Review `Name`, `LongName` and any schedule properties against known Room numbers and names. Record the observed mapping for this export. Preserve leading zeros, exact labels, missing fields and source locators. |
| Register geometry | Resolve the object's representation context and placement chain into the declared project/frame basis, including link/federation transforms if applicable. Record original units and conversions. Confirm axes, scale, rotation and offsets against registered plans before bulk conversion. |
| Extract the footprint | Inspect a suitable footprint representation when present and corroborated. If the output supplies only body geometry, derive a candidate plane section at the documented served-level basis and compare the result with the scheduled boundary and plan. Retain original representation, transformation, method and all boundary loops. Keep rooms provisional when the supported extraction cannot establish their footprint. |
| Compare quantities | Record the exported quantity set, quantity name and units and any separately calculated area. Distinguish net/gross quantity and room volume from the footprint measurement and from ceiling height. Verify per-space units and project defaults before conversion and record the normalization. Resolve the chosen room-area basis against the source and consumer. |

Do not flatten raw geometry to fit a review-only single ring. Keep raw curves/loops or their source representation references and document any sampling used to prepare the normalized vertices. Check for invalid rings, misplaced holes, disconnected pieces, nested overlaps and unsupported placements. Treat an unplaced or unenclosed schedule row as a finding even if it is absent from the IFC. Compare individual Rooms and their attributes, not just the export totals.

The IFC4 definitions provide reference points for this probe. Use the actual export schema and verified content to decide what can be loaded. [buildingSMART IfcSpace](https://standards.buildingsmart.org/IFC/RELEASE/IFC4/ADD2/HTML/schema/ifcproductextension/lexical/ifcspace.htm)

## Load the shared Space record

| Space field | IFC intake mapping |
| --- | --- |
| `id` | Stable project Space ID, linked to the source IFC object in the geometry companion. |
| `name`, `room_number`, `level` | Reviewed label mapping and primary served level. Use a neutral working description for an unnamed area and preserve the absent source name in its evidence. Keep unsupported room numbers null. Use the existing multi-level convention in [Space Context](../../ontology/canonical-model/space-context-v0.3.md#architectural-intake-levels-and-mounting). |
| `area_sq_ft`, `area_basis`, `area_note` | Load the reviewed square-foot value and accepted basis from the available observations. Note the original quantity, unit and source or measurement basis. Leave an unresolved value null with the existing unknown basis. |
| `drawing_page_ids`, `source_ref_ids` | The existing schema requires at least one of each. Link the actual plan/schedule sheet or recorded review-page export for the Room and cite its IFC object/source evidence. A Revit plan PDF used for corroboration needs no editable room markup. If a project supplies IFC alone, obtain or produce a traceable review page before loading the final conforming record. |
| Classifications, code and lighting references | Use existing null or unknown values where supported and empty light/zone lists at room-only intake. Add reviewed classifications and actual lighting links in their later steps. |

Validate each record against the [same Space schema](../../../schemas/space.schema.json) used by the PDF route. Keep IFC identity, source values, transforms and full boundary topology in the geometry companion. Keep the schedule comparison, evidence crosswalk and unresolved differences alongside the nominated revision.

## Work products

| Product | Contents |
| --- | --- |
| Space records | Reuse the existing [Space schema](../../../schemas/space.schema.json) as written. Retain the same field definitions and stable Space IDs. |
| Accepted footprints | `space_id`, `level`, `frame_id` and `vertices` where the input meets the existing single-ring checker contract. Preserve the full IFC boundary loops in the geometry companion. |
| Room geometry companion | IFC identity, raw loops, coordinate registration, source and decision references, area and boundary details, room-height and ceiling-height evidence, origin and review status |
| OIL ROOM MANIFEST | One row per Space from the revisioned room records, with accepted/provisional scope traceability |
| Findings and acceptance | Affected room or area, source and candidate revisions, discrepancy and disposition, reviewer, reviewed extent and date |

See the [record contract](../../ontology/project-records.md#room-intake-records). Record Revit room height and ceiling height separately, with independent support for ceiling height. Leave unsupported attributes unresolved. Where a required upstream field cannot be evidenced, retain a candidate finding and defer the conforming record for that room.

## Acceptance checks

| Check | Hold the affected scope for review when |
| --- | --- |
| Count and identity | IFC and placed schedule records fail to reconcile, IDs repeat or GUID changes are unexplained |
| Area | The difference exceeds the reviewed, same-basis tolerance or the basis or units are unresolved |
| Geometry | A ring is invalid, a hole remains unresolved, or overlaps or nesting disagree with source evidence |
| Coverage | The visual comparison finds an in-scope area without an accepted Space or a documented disposition |
| Review | Human acceptance for the named input/output revisions and scope is missing |

Matching totals alone are insufficient. Classify every in-scope area as accepted or open with documented disposition, and mark exclusions separately. Preserve previously accepted geometry while the candidate revision is under review.

## First pilot and build order

1. **Probe** a small project. Record IFC profile, file size, level and room coverage, quantity fields, export lineage and GUID stability on repeat export. Compare with the room schedule and PDFs. Decide whether to proceed with extraction.
2. **Extract** footprints and test coordinate registration, schedule reconciliation and sheet overlays. Include at least one irregular or nested room if the pilot has one. Retain unsupported geometry cases as findings.
3. **Record** candidate Space records, footprint and companion data, and verify the topology and coordinate frame against the project checks. Review the tolerance and the proposed defaults before finalizing the companion schema.
4. **Connect** the reviewed room revision to lighting, COMcheck and gbXML/load-model reconciliation. Each consumer confirms compatibility independently.

See [Space Intake Reconciliation](../../validation/space-intake-reconciliation.md) for the common output and evidence gate.
