---
title: MEP Design Lifecycle
page_type: playbook
page_status: draft
confidence_level: low
domain_primary: mep-design
ai_role: prescriptive_standard
decision_axes: [project_intake, room_source, discipline_handoff, milestone_acceptance]
---

# MEP Design lifecycle

This draft defines the initial MEP workflow and proposed skills. Preserve process step IDs when refining the procedures. Start at S1 on a new project. On an existing project, read the Project Status Log and verify the current source and work-product revisions before resuming the relevant step.

```mermaid
flowchart TD
    Start["S1–S3 · Project setup"] --> Revit["S4–S12 · Revit path"]
    Start --> CAD["S13 · AutoCAD path"]
    Revit --> Backgrounds["M2 · Initial documentation"]
    CAD --> Backgrounds
    Backgrounds --> Intake["I1–I2 · Charter and rooms"]
    Intake --> Mech["Mechanical design"]
    Intake --> Lighting["I3–I12 · Lighting and COMcheck"]
    Intake --> Equipment["E1–E6 · Equipment schedules"]
    Equipment -->|"E5 · Heat-load handoff"| Mech
```

Apply [Project Information Intake](processes/project-information-intake-v0.1.md) during S1–S2, I1 and later source updates. It routes durable information into EDR RECORDS, findings into ISSUES and PE-authorized external questions or notices into RFI REGISTER.

See the [skill inventory](skill-inventory.md), [lighting and equipment handoffs](../interfaces/discipline-handoffs.md) and [project data space](../engineering-data/project-data-space.md).

## Setup and backgrounds (S1 to S13)

Project setup recognizes existing folders, sources and completed work. During S1, use [Project Slack channel setup](processes/project-slack-channel-v0.1.md) to find or create the channel and record its link. Revit preparation and CAD background preparation remain manual. S3 uses the active organization's shared financials procedure, with agent source checks and project-lead disposition.

| # | Step | Who | Skill | Output |
| --- | --- | --- | --- | --- |
| S1 | Copy the MEP template folder into `KIS Engineering/Projects/<client>/`, rename to the project | Project lead | `project-setup` checks it | Project folder |
| S2 | Place or verify architectural files in `Info Xchg - Incoming/` | Project lead | `project-setup` registers them | Source list with revisions |
| S3 | Resolve the active org-financials Project Payments register; verify a unique project/scope row and Sales Order X. Invoke Financial Startup when missing, ambiguous or unverified. | Agent checks; project lead disposes | [Financial setup handoff](processes/project-financial-startup-v0.1.md) | Success/failure only for **M1 Sales order validated** |
| S4 | Select the Revit path when a usable model is available. Store Revit model files and backgrounds exported from Revit in `Drawings/Revit/`, relative to the project root. | Project lead | — | Path recorded |
| S5 | Add and name Rooms. Consider Spaces as needed. | Project lead | `revit-model-prep` checklist | Rooms in the model |
| S6 | Clean up with Pollination and prepare the load-model handoff (gbXML for TRACE 3D Plus) | Project lead | `revit-model-prep` checklist | Drawings/Revit/ |
| S7 | Prepare the IFC input for spatial intake (export setup pending) | Project lead | `revit-model-prep` checklist | IFC file |
| S8 | Print or export the sheet set | Project lead | `revit-model-prep` checklist | Sheet PDFs |
| S9 | Export sections, elevations, enlarged details, schedules as needed | Project lead | `revit-model-prep` checklist | View PDFs |
| S10 | Confirm IFC coverage for spatial data, equipment families and quantities | Project lead | `revit-model-prep` checklist | IFC file (see [export options](../governance-and-doctrine/open-decisions.md#ifc-export-setups)) |
| S11 | Export 2D CAD backgrounds from Revit (2D CAD workflow only); store the exported backgrounds in `Drawings/Revit/` | Project lead | `cad-background-prep` checklist | `Drawings/Revit/` background exports |
| S12 | Place the floor plan, RCP, site and demo backgrounds into templates | Project lead | `cad-background-prep` checklist | Drawings/Bkgnd/ and M2 evidence |
| S13 | Place the architect's 2D CAD into the background templates | Project lead | `cad-background-prep` checklist | **M2 Initial documentation complete** (both paths) |

**Revit files and backgrounds:** Store Revit model files and backgrounds exported or pulled from Revit in `Drawings/Revit/`, relative to the project root. At intake, place received Revit models there and record that actual location in the source inventory. Keep other incoming source documents in `Info Xchg - Incoming/`; do not create a second working Revit model location there.

### S1–S3 satisfaction criteria

| Step | What satisfies it | Short result examples |
| --- | --- | --- |
| S1 | The correct working project folder is located under the configured client/project root, its identity and usable template structure are checked, and its actual location is recorded. Reuse a satisfactory existing folder; create only what is missing. | Existing folder verified; New folder created and verified |
| S2 | Received architectural sources are accessible in `Info Xchg - Incoming/` (Revit model files in `Drawings/Revit/`) or their explicitly mapped project location, with source inventory, identifiable revisions and governing-source basis recorded. Record unavailable/unknown sources as findings. Background drawing completion belongs to M2, not this receipt/inventory step. | Received sources registered; Source revision needs review |
| S3 | The unique project/scope payment row has Sales Order X, or Financial Startup returns Verified. Retain only success/failure. No retained detailed S3 report or designated results folder is required. Delete temporary financial working information after disposition, preserving original financial records. | Financial startup verified; Financial startup not verified |

Record step dispositions under the adopted playbook definition, following the core step directive. These criteria clarify existing S1–S3 meanings without renumbering the steps. Earlier evidence must be checked against these explicit criteria; do not assume prior work was verified.

M2 applies to either background path. A native Revit project completes the gate with the applicable model, sheet and view evidence. For 2D work, include the prepared template backgrounds.

## Intake and electrical lighting (I1 to I12)

After I2, mechanical and electrical consume the accepted room set. Repeat I4–I8 until the reviewed zone design satisfies the applicable checks before placing devices on the plans. Every later lighting change returns to I5.

| # | Step | Who | Skill | Output |
| --- | --- | --- | --- | --- |
| I1 | Identify project contacts and project-specific email addresses for PE role confirmation, including the financial client. Record project context in CHARTER, durable statements in RECORDS and consequential findings in ISSUES. Apply the RFI escalation rule. | Agent drafts, project lead confirms | [Information and Charter intake](processes/project-information-intake-v0.1.md) | EDR CHARTER, SCOPES, RECORDS and ISSUES; authorized RFIs as applicable |
| I2 | Use Revit Rooms identified at S5 and exported to IFC at S7, or apply the PDF room-identification rules for drawing-governed areas | Agent prepares, project lead accepts | [Room Manifest](processes/room-manifest-v0.1.md) | EDR Room Manifest and **M3 Rooms complete, disciplines split** |
| I3 | Record building information, spaces and COMcheck project inputs | Agent | `energy-code-intake` | EDR COMcheck tab |
| I4 | Set the energy-code room type for each room | Agent prepares, project lead reviews | `energy-code-by-room` | Zone manifest |
| I5 | Set subzone requirements (daylight, occupancy, time switch) and draw their geometry | Agent prepares, project lead reviews | `energy-code-by-room` | Zone manifest with subzones; no fixtures needed |
| I6 | Develop the fixture schedule from the chosen go-by with fixture wattage and type | Agent prepares, project lead chooses go-by | `lighting-schedule-extraction`, `go-by-finder`, `lighting-energy-data` | EQ Selections/SCHED LIGHTING |
| I7 | Mark the zones on a PDF for working review | Agent prepares, project lead reviews | `pdf-markup` | Zone review markup |
| I8 | Check zones against reviewed energy-code calculations and exceptions. Repeat I4–I8 until settled | Agent prepares, project lead accepts | `energy-code-by-room` | Code check results |
| I9 | Place switches and sensors on CAD or Revit plans, by the project lead or the agent | Project lead or agent | `control-device-placement` | Plans with devices |
| I10 | Develop the lighting design and room-by-room controls narratives. Return to I5 after every lighting change. | Designer with agent | `controls-narrative` | Narratives, updated zones |
| I11 | Final lighting validation from PDF printouts | Agent prepares, project lead accepts | `lighting-design-validation` | Findings and **M4 Lighting validated** |
| I12 | Build the COMcheck project from spaces, fixtures and controls using the existing automation | Agent | `comcheck-project-build` | COMcheck project and **M5 COMcheck built** |

## Lighting producer gates

The [M1/M2 intake playbooks](phase-1-intake-process-map-v0.2.md) cover room identification and source lighting intake. Use [M3 Pass A](processes/room-energy-code-analysis-v0.1.md) for classification and applicable requirements and [Pass B](processes/lighting-zone-manifest-v0.1.md) for functional groups and daylight review. Record each gate with its own outputs, scope and review evidence. The MEP M1–M6 IDs continue to track the lifecycle milestones.

| Producer | Intake or analysis gate | MEP step and gate evidence |
| --- | --- | --- |
| [Room Manifest](processes/room-manifest-v0.1.md) | M1 room inventory | I2 / M3. Reconciled Space IDs, governing source and revision, accepted scope and reviewed boundaries or explicit findings. |
| [Light Point Manifest](processes/light-point-manifest-v0.1.md) | M1 preliminary observation and names. M2 fixture schedule and takeoff reconciliation. | Begin with I2 observations and anchors. At I6 reconcile the schedule, types, physical occurrences, room/type counts and source controls. Preserve approved names and IDs. |
| [Room-to-Energy-Code Analysis](processes/room-energy-code-analysis-v0.1.md) | M3 Pass A classification and applicable requirements | I3–I4 establish the code basis and review classification, applicability and exceptions per Space. I8 verifies the design inputs and closes or carries code findings. |
| [Lighting Zone and Subzone Manifests](processes/lighting-zone-manifest-v0.1.md) | M3 Pass B source/code/daylight screening and functional zone reconciliation | I5 starts functional and daylight geometry. I6–I8 reconcile Light Points, schedule watts and control evidence into approved leaf membership and daylight areas. Return after affected design changes. |

The four outputs feed [I11 lighting QC and I12 COMcheck](../interfaces/lighting-manifest-exchange.md) and the placement evidence at I9. The [COMcheck build process](processes/comcheck-project-build-v0.1.md) governs project import and updates. LV M4 channel and controller allocation remains in the LV package.

## Equipment schedule (E1 to E6)

This runs alongside lighting and feeds heat loads back to mechanical.

| # | Step | Who | Skill | Output |
| --- | --- | --- | --- | --- |
| E1 | Extract objects, families, block names and quantities from IFC or DXF | Agent | `equipment-extraction` | Equipment list |
| E2 | Build known equipment into the SCHED ED template and check against the go-by | Agent prepares, project lead chooses go-by | `equipment-schedule-build`, `go-by-finder` | EQ Selections/SCHED ED |
| E3 | Find datasheets in the equipment library or on the web and fill plumbing and electrical data | Agent | `datasheet-retrieval` | Datasheets, filled columns |
| E4 | Calculate equipment heat loads using the schedule workbook | Agent with the project lead | `equipment-heat-loads` (rules to write) | Heat load columns |
| E5 | Notify mechanical that the revisioned equipment heat loads are ready for the load model | Agent | `equipment-heat-loads` | Notice to mechanical |
| E6 | Design changes, then finalize and uprev a schedule snapshot | Project lead, agent records | `schedule-snapshot` | **M6 Equipment schedule snapshot finalized** |

## Validation (V1, V2)

Run the proposed `project-validation` at any review point. It records findings for human disposition.

| # | Checks | Compared across |
| --- | --- | --- |
| V1 | Lighting fixtures: type, count, location | Drawings, IFC, EDR, schedules |
| V2 | Equipment: receptacle type, pipe size, existence, quantity, location, panel circuiting, lighting controls, energy code | Drawings, IFC, EDR, schedules, panel schedules |

## Milestone evidence

Use M1–M6 as local progression numbers. Use the qualified ID when referring to a milestone outside the package. Lighting and equipment may advance in parallel. Record each gate against its own evidence and scope.

| Local | Qualified ID | Name | Evidence to record |
| --- | --- | --- | --- |
| M1 | `kis.mep-design:M1` | Sales order validated | Project folder, source inventory and S3 financial-check success/failure returned by org-financials; original financial records remain in their existing systems; no detailed S3 report is retained; project-lead acceptance |
| M2 | `kis.mep-design:M2` | Initial documentation complete | Chosen background path, applicable exports and background revisions, and dispositions for outstanding inputs |
| M3 | `kis.mep-design:M3` | Rooms complete, disciplines split | Accepted room revision and reviewed scope, open or excluded areas, and mechanical/electrical handoff record |
| M4 | `kis.mep-design:M4` | Lighting validated | Final PDF printout revisions, validation findings, return-loop dispositions and human acceptance |
| M5 | `kis.mep-design:M5` | COMcheck built | COMcheck project artifact/revision and originating room, fixture, control and code-basis revisions |
| M6 | `kis.mep-design:M6` | Equipment schedule snapshot finalized | Finalized SCHED ED snapshot, basis revisions and mechanical heat-load handoff status |

Record pending exceptions with scope and downstream impact. An open area stays provisional, and its acceptance is recorded separately when resolved.
