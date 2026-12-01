---
title: MEP Design Domain Package Contract
page_type: governance
page_status: draft
---

# MEP Design domain package contract

| Field | Value |
| --- | --- |
| Package ID | `kis.mep-design` |
| Repository | `kissolutions/mep-design` |
| Version and maturity | v0.1 draft scaffold |
| Parent | KIS Systems Engineering Framework |
| Current domain | Project setup and backgrounds, room intake, electrical lighting and COMcheck, equipment coordination, mechanical heat-load handoff and interdisciplinary checks |
| Agent entry points | [AGENTS.md](../../AGENTS.md), [CLAUDE.md](../../CLAUDE.md) |
| Workflow | [Lifecycle and milestones](../design-playbooks/mep-design-lifecycle.md) |
| Data and validation | [Project records](../ontology/project-records.md), [discipline handoffs](../interfaces/discipline-handoffs.md) and lifecycle validation steps |

## Reference revisions

| Reference | Role |
| --- | --- |
| [knowledgebase_wikijs @ a119fac](https://github.com/kissolutions/knowledgebase_wikijs/tree/a119fac2e4a30ca78c620ff7da1eefbf167e3beb) | Parent taxonomy, process format, evidence and the P17 Project Status Log |
| [lv-lighting-design @ 93683d3](https://github.com/kissolutions/lv-lighting-design/tree/93683d3290fc9edbd621797d557ffe08be22f807) | Space record, source review and potential lighting method reuse |
| [controls-engineering @ 5fc2c03](https://github.com/kissolutions/controls-engineering/tree/5fc2c037dda8e80370adb4bba912cd86c6801a13) | Package contract, repository boundary and workflow layout. See [controls workbook references](../engineering-data/project-data-space.md#controls-workbook-references) for the PER and EDP template revisions. |

Use the parent framework's terms and evidence model. Keep MEP process IDs and milestones qualified by package when exchanged across repositories. A future mechanical, plumbing, electrical or PM split is an open architectural possibility.

The producer records the package and process revisions, registered source revisions, authoritative working and accepted output revisions, reviewed scope, and exclusions and unresolved items. A consumer records the input revision it used. Keep a candidate revision alongside the existing accepted revision until the responsible human has disposed of the changes for the affected scope.

The scaffold uses versioned engineering documents, blank starting templates and an offline lighting manifest checker and projector. Validate live intake, model authoring and COMcheck adapters against the project evidence before production use.
