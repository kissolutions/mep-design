---
title: MEP Lighting Manifest Exchange v0.1
page_type: reference
page_status: draft
---

# Lighting manifest exchange

Use this versioned exchange to carry reviewed room, code, zone, daylight and fixture records from project storage to lighting QC and COMcheck. It also retains frame and anchor references for future CAD automation. Start with the [four producer gates](../design-playbooks/mep-design-lifecycle.md#lighting-producer-gates).

## Assemble the exchange

Generate or assemble one JSON exchange conforming to the [v0.1 schema](../../schemas/lighting-manifest-v0.1.schema.json). Treat it as a projection of the project's designated records. Make corrections in the governing record and regenerate. Record all source revisions and their scope in the project file inventory. Start with reviewed rooms, then add zones, fixtures and COMcheck settings as they are available.

| Exchange records | Source and mapping |
| --- | --- |
| `spaces[]` | `spaces[].id` or the stable OIL **Room ID**. Keep the source room number separate. Carry name, level, scope, reviewed floor area/basis, energy-code use, evidence and review reference. `inventory_only` maps to the reviewed inventory disposition. Reference geometry from the room-geometry companion. |
| `room_code_analysis[]` | Reviewed Pass A record per Space. Carry daylight disposition and each applicable function's requirement, source condition, review result and evidence. Retain the full requirements matrix in the project. |
| `zones[]` | Functional zone ID, label, label mode and `parent_zone_id`. Invert Space `light_zone_ids` references and include children's served Spaces in parent scope. Retain reviewed shared-room membership with its authorizing decision. Copy applicable control-area basis and narrative separately from fixture wattage. |
| `daylight_areas[]` | [Subzone review register](../design-playbooks/m3-subzone-extraction-v0.1.md) `daylight_areas[]`, its review disposition, and registered polygons if available. Use `light_ids` to map to fixture occurrence IDs. Preserve uncertainty about geometry and controls. |
| `fixtures[]` | Light Point ID and leaf ownership, DXF block instance identity, Revit fixture instance identity, or a reviewed OIL count-group ID. Preserve approved Light Point names, labels, observation IDs and review references for display overrides. A physical instance has quantity 1. Pending M2 type reconciliation, a provisional Light Point may carry a null fixture type and unknown watts. A reviewed count group can stand in for several equivalent instances. Qualify source object IDs by their document/model and identity so repeated views resolve to the same occurrence. |
| `fixture_types[]` | Governing lighting schedule identity, mark and planned connected watts per fixture. Keep scope exclusions separate. Carry source versus selected watts in the source records and select the reviewed basis explicitly. |
| `frames[]`, `geometry` and `anchor` | Frame ID, served level, units, origin, axes and registration evidence. Geometry carries outer and inner rings in the named frame. Keep raw-source coordinates and verified transforms in the project geometry records. A footprint can have pieces on separate served levels. |
| `comcheck` | The OIL **COMcheck** project settings and reviewed mapping profile, with Building Area records and exact activity enum per included Space. Keep external project/record IDs in the target-project mapping retained in the OIL. |

### Current OIL intake

Use the current OIL while the workbook remap is pending. Read by table headings, retain source-cell locators and check the workbook variant before mapping.

- **Room Manifest** supplies **Room ID**, **Room / space**, **Room type**, **TRACE area (ft²)**, **Verified area (ft²)**, **Source** and **Boundary or assignment note** when present. Read the selected area and its verified basis separately from the raw values. Map **Room type** after reviewing whether it is an observed use or an energy-code classification. A reported **COMcheck space ID** may refer to old report grouping and needs reconciliation with the selected target and ID type.
- **COMcheck** supplies project settings and fixture takeoff. Label aliases such as **Project** need an explicit workbook mapping. Use **Fixture mark** and **Schedule W per fixture** for definitions, and the table with **Room ID**, **Fixture mark** and **Plan qty** for current assignment counts. Reconcile grouped rows, scope exclusions, duplicate view counts and differences between report and plan. Use reviewed assignment **COMcheck controls** and source evidence for exact supported flags. A blank control cell stays unknown.
- Keep an existing report's named spaces and project ID as history until selected and reconciled. The v0.1 projection uses one activity space per included Space. A legacy report that combines several rooms under one activity needs an explicit remap before the existing project is updated.
- If the OIL lacks geometry, accepted count groups can feed quantitative QC and COMcheck inputs. Add registered geometry and individual fixture IDs for spatial QC, daylight membership and CAD placement. Existing OIL templates need a reviewed mapping before unattended workbook import or writeback.

## Generate the handoffs

```bash
python -m pip install -r requirements.txt
python scripts/build_lighting_handoffs.py examples/synthetic-lighting-manifest.json lighting-handoffs.json
```

Use a new output path. On a project, substitute the project-local manifest path and save the report in approved project storage. The command validates the schema, references, hierarchy, duplicate fixture identities and served-level coherence where declared. It produces a read-only report. It makes no workbook, model or COMcheck changes. The synthetic example tests the record contract and uses example-only code and activity tokens.

### Lighting QC and future CAD

- `lighting_qc` reports counts and connected watts by Space, functional zone and daylight area, with pending review/geometry findings. Parent totals derive from children. The included project total counts each occurrence or accepted group once. Daylight areas may overlap and their totals are independent. Unknown fixture watts propagate to an unknown total for the affected scope.
- Reconcile aggregate counts against the current drawings/model and schedule. Use registered geometry and the source-review procedures to verify point containment, daylight membership, overlaps, scale and boundary cases. The report validates links and sums. Geometric intersections, polygon topology and compliance require separate checks.
- A CAD consumer uses stable Space, leaf zone and fixture IDs with reviewed frame/anchor references. Before native placement, verify a source-to-working-frame transform and inspect distributed check points. Use reviewed device/served-zone associations and block or family mappings at I9. Quantity-only groups and unregistered anchors require separate placement evidence.

### COMcheck inputs

`comcheck` projects reviewed settings, building areas, rooms, fixture definitions and assignments. It preserves area basis and distinguishes activity type, fixture type and assignment membership. The v0.1 projection covers interior lighting by the space-by-space method. Building-area-only compliance methods, exterior lighting, and the track-light configuration and allowances remain outside the tested profile.

| Input | Handoff rule |
| --- | --- |
| Room with no fixtures | Include the room with its reviewed no-fixture disposition. Unknown coverage prompts a finding. |
| Building Area | Retain the independently reviewed `floor_area_sq_ft` and classification. Compare the sum of mapped room areas and record an approved explanation when different. |
| Controls | Supply exact flags verified for the selected code and COMcheck profile. The first-pass pilot demonstrated manual-on, time switch, occupancy, restricted auto partial-on, bi-level, automatic daylight side and automatic daylight top. Keep occupancy, vacancy and partial-on as separate design behavior. Map through the tested profile and human review. A zone or sensor name alone is insufficient. |
| Assignment | Group by Space, fixture type and exact reviewed control set. `null` is unknown and `[]` is a reviewed absence of modeled flags. Omitted flags from the profile are reviewed off. Different control sets generate separate assignment candidates. A target adapter must demonstrate it can store and reconcile distinct same-mark groups before using them. |
| IDs | Carry contributing fixture IDs for audit. Preserve confirmed COMcheck Building Area IDs/keys, room and lighting space IDs, fixture schedule IDs/keys and assignment IDs in the target-specific crosswalk. Treat the control set as a grouping basis, with persistent ID reconciliation on group splits or merges. |

The pilot XML used these exact flag pairs. Confirm the profile against the selected code/edition and target workflow before using them in another project.

| Piloted control | XML `lightingControl/type` |
| --- | --- |
| Manual on | `LIGHTING_CONTROL_MANUAL_ON` |
| Time switch | `LIGHTING_CONTROL_INTERIOR_TIMESWITCH` |
| Occupancy | `LIGHTING_CONTROL_OCCUPANCY_SENSOR` |
| Restricted auto partial-on | `LIGHTING_CONTROL_RESTRICTED_AUTO_PARTIAL_ON` |
| Bi-level | `LIGHTING_CONTROL_BILEVEL_LIGHTING` |
| Automatic daylight side | `LIGHTING_CONTROL_AUTOMATIC_DAYLIGHT_SIDE` |
| Automatic daylight top | `LIGHTING_CONTROL_AUTOMATIC_DAYLIGHT_TOP` |

Proceed to an adapter trial only when `ready_for_adapter_trial` is true. This status covers the projected data and evidence references. Test the actual workbook or XML/API mapping and supported enums with a read-only comparison and a disposable new project before a live change. Follow the [COMcheck project build process](../design-playbooks/processes/comcheck-project-build-v0.1.md). The projection produces JSON for that workflow. Native XML generation, COMcheck writes and native CAD placement use downstream tools.
