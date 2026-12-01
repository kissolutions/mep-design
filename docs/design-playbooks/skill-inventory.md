---
title: MEP Design Skill Inventory
page_type: reference
page_status: draft
---

# Proposed skill inventory

The 21 names and maturity labels are proposals. The maturity column describes the cited source implementation. This repository contains the [four lighting producer gates](mep-design-lifecycle.md#lv-derived-lighting-producer-gates) and the [COMcheck build](processes/comcheck-project-build-v0.1.md) procedure, with a shared [manifest exchange and offline handoff](../interfaces/lighting-manifest-exchange.md). The inventory retains the source maturity for each proposed skill.

Thirteen skills are new, four have partial LV go-bys, one has existing LV functionality with a proposed transfer, one uses existing COMcheck automation and two stay manual.

| Skill (proposed) | Proposed scope | Steps | Reference and notes | Source maturity |
| --- | --- | --- | --- | --- |
| `project-setup` | Checks folder against template, opens the project data space, registers sources, records milestones | S1–S3 | Data space holds the status log, manifests and calculations, revisioned and saved to the project folder, as controls-engineering does with its PER and EDP | New |
| `revit-model-prep` | Project team's checklist for rooms, Pollination, heat load exports, IFC, sheets and views | S4–S10 | Manual checklist. IFC export setups are open. | Manual |
| `cad-background-prep` | Project team's checklist for 2D backgrounds into templates | S11–S13 | Stays manual | Manual |
| `project-charter-intake` | Fills the OIL charter; looks up the AHJ | I1 | — | New |
| `revit-room-intake` | IFC rooms into the ROOM MANIFEST tab | I2 | [Draft Revit space intake process](processes/revit-space-intake-v0.1.md) | New |
| `pdf-markup` | Room geometry from PDFs and zone markups for working review | I2, I7 | [MEP PDF room identification](processes/pdf-room-markup-v0.1.md) for I2. LV zone markup is the I7 go-by. | Built in LV, to move |
| `energy-code-intake` | Building, space and boilerplate data for COMcheck | I3 | — | New |
| `go-by-finder` | Finds the selected go-by and uses its schedule format | I6, E2 | The project lead identifies the go-by by partial project and client name. The agent searches Google Drive | New |
| `lighting-schedule-extraction` | Fixture takeoff into SCHED LIGHTING | I6 | Candidate methods from LV Lighting Design | Partial in LV |
| `energy-code-by-room` | Code room types; subzone requirements and geometry; code calculations and exceptions | I4, I5, I8 | LV zone, subzone and daylight go-bys. Build initial geometry before fixtures, then add fixture evidence for checks | Partial in LV |
| `control-device-placement` | Places wall switches and occupancy sensors using reviewed source and placement rules | I9 | Go-by: lv-lighting-design places devices on markups; formalize and pull out or duplicate, with CAD and Revit as the target | Partial in LV |
| `lighting-energy-data` | Wattage and type into schedules and COMCHECK tab | I6 | — | New |
| `controls-narrative` | Room-by-room narratives with the designer | I10 | lv-lighting-design sequence work | Partial in LV |
| `lighting-design-validation` | Final check from PDF printouts | I11 | May reuse LV light point review | New |
| `comcheck-project-build` | Builds the COMcheck project | I12 | Existing project automation cited in the draft | Existing automation |
| `equipment-extraction` | Families, blocks and quantities from IFC or DXF | E1 | — | New |
| `equipment-schedule-build` | Fills SCHED ED | E2 | — | New |
| `datasheet-retrieval` | Datasheets with plumbing and electrical data | E3 | KIS Engineering/EQ Library first, then the web; capture new datasheets in the approved project or equipment library as applicable | New |
| `equipment-heat-loads` | Heat load rules and the hand-off to mechanical | E4, E5 | Calculation exists in the spreadsheet | New |
| `schedule-snapshot` | Finalizes and uprevs a schedule snapshot | E6 | — | New |
| `project-validation` | Cross-checks fixtures and equipment | V1, V2 | — | New |

## Pinned LV go-bys

Make adoption decisions per method and verify output against the MEP workflow. Record whether MEP references, extracts or maintains a copy of each method.

| Reuse candidate | Pinned source | What to carry forward |
| --- | --- | --- |
| PDF room and zone markup | [Architectural Space intake](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/design-playbooks/architectural-space-intake.md), [visual spatial extraction](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/design-playbooks/visual-spatial-extraction.md), [markup generator](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/generators/milestone_markup.py) | Provenance, visual reconciliation and stable annotation IDs for working review |
| Light Point manifest | [Light Object](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/ontology/canonical-model/light-object.md), [intake exporter](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/generators/export_intake.py), [review packages](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/design-playbooks/milestone-review-packages.md#visual-review-and-light-point-presentation) | Capture each fixture point once on PDF-based jobs and reuse it in geometric checks |
| Zones and subzones | [Zone hierarchy](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/ontology/canonical-model/zone-hierarchy-v0.7.md), [subzone extraction](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/design-playbooks/m3-subzone-extraction-v0.1.md), [subzone review schema](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/schemas/subzone-review-v0.1.schema.json) | Reviewed room-to-zone rules, parent/child zones, separate daylight evidence and occupancy clusters |
| Control-device placement | [Placement rules](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/design-playbooks/milestone-review-packages.md#wall-control-and-sensor-location-priority), [topology device review](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/ontology/canonical-model/topology-device-review-v1.1.md), [markup legend](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/design-playbooks/control-system-markup-legend.md) | Source location priority and reviewed fallback positions for wall controls and sensors. Target CAD blocks or Revit families. |
| Lighting schedule | [Fixture schedule and Light Point identity](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/design-playbooks/m2-fixture-numbering.md), [fixture schedule validation](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/validation/fixture-schedule-consistency.md) | Preserve source type, location and assembly evidence alongside the proposed fixture selection and loads |
| Controls narratives | [Sequence assignments](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/ontology/canonical-model/m3-sequence-assignments-v0.1.md), [sequence code validation](https://github.com/kissolutions/lv-lighting-design/blob/93683d3290fc9edbd621797d557ffe08be22f807/docs/design-playbooks/sequence-code-validation-v0.1.md) | Zone-based behavior, source/review evidence and traceable narrative changes |

See the [discipline handoffs](../interfaces/discipline-handoffs.md#lighting-to-native-plans-qc-and-comcheck) for the MEP design sequence. LV-specific channel, topology and PDF package conventions remain with the LV package.
