---
title: MEP Design Project Data Space
page_type: reference
page_status: draft
---

# Project data space

At S1 use the established project folder under `KIS Engineering/Projects/<client>/`. Keep other incoming source files in `Info Xchg - Incoming/`, Revit model files, backgrounds exported or pulled from Revit, and applicable load-model exports under `Drawings/Revit/`, other CAD backgrounds under `Drawings/Bkgnd/`, and equipment and lighting schedules under `EQ Selections/`. Use a project-designated working area for the status log, manifests, calculations, findings and acceptance evidence. Record their project-relative locations as part of the file inventory. Respect existing project folder names; explicitly map any adopted aliases instead of creating duplicate folders. S3 financial checks retain success/failure only, with no detailed-results folder or report. Delete temporary financial working information after disposition; original financial records stay in their existing systems.

| Work product | Startup action |
| --- | --- |
| Project Status Log | Use the [parent P17 template](../../templates/project-data/PROJECT_STATUS_LOG_TEMPLATE.md). Maintain a single working `project-status-log.md` through the project. |
| Project file and source inventory | Start from the [blank index](../../templates/project-data/PROJECT_DATA_INDEX_TEMPLATE.md) or use equivalent existing project registers. Record actual filenames, source revisions, authority, status and archive locations. |
| Engineering Data Register (EDR) | Use the [blank EDR](../../templates/engineering-data-register/README.md) or the project's approved legacy OIL. Record Charter, Room Manifest, COMcheck inputs and the four simple SCOPES, ISSUES, RFI REGISTER and RECORDS lists. Identify each revision and authority. |
| SCHED LIGHTING and SCHED ED | Use the existing approved workbook templates or the authorized go-by format. Record the template or go-by revision and selected source references. |
| Room/zone manifests, calculation inputs, findings and handoffs | Include their revisions and source/evidence locations in the working inventory. Record the [lighting manifest exchange](../interfaces/lighting-manifest-exchange.md) and derived reports with their input revisions. Record milestone acceptance and open scope explicitly. |

Use [Project Information Intake](../design-playbooks/processes/project-information-intake-v0.1.md) to capture durable records, resolve internal findings and determine whether the PE wants a formal external RFI. The four EDR lists provide the working records for that procedure.

## Controls workbook references

These blank templates are the controls-engineering references for register layout and work-product governance. MEP projects use their applicable EDR and schedule workbooks. When the project already has a PER or EDP, record its actual revision and use its existing IDs and evidence.

| Register | Templates at the original layout reference `5fc2c03` | Current controls template references at `edc452f` |
| --- | --- | --- |
| Project Engineering Register (PER) | [v1.2](https://github.com/kissolutions/controls-engineering/blob/5fc2c037dda8e80370adb4bba912cd86c6801a13/templates/project-engineering-register/PROJECT_PER_v1.2.xlsx) | [v1.3](https://github.com/kissolutions/controls-engineering/blob/edc452fe9d9ddd1ec878a7870c66c5fb3d8860ec/templates/project-engineering-register/PROJECT_PER_v1.3.xlsx). Same 17-sheet structure as v1.2, with non-structural values cleared. |
| Equipment / Device / Points (EDP) | [v1.0](https://github.com/kissolutions/controls-engineering/blob/5fc2c037dda8e80370adb4bba912cd86c6801a13/templates/equipment-device-points/Equipment_Device_Points_Template_v1.0.xlsx) | [v1.1](https://github.com/kissolutions/controls-engineering/blob/edc452fe9d9ddd1ec878a7870c66c5fb3d8860ec/templates/equipment-device-points/Equipment_Device_Points_Template_v1.1.xlsx). Adds disposition, power and conductor details, fail-behavior fields and 4–20 mA use class. |

## Archives

Archive the full Project Status Log with the manifests, calculated documentation and other work products applicable to that archive revision. Inventory the included files and revisions, identify any externally retained sources or exclusions, and retain earlier accepted archives. Include the log's revision or SHA-256 in the archive inventory. Preserve the same live log and append dates and corrections in accordance with the [P17 standard](https://github.com/kissolutions/knowledgebase_wikijs/blob/a119fac2e4a30ca78c620ff7da1eefbf167e3beb/governance-and-doctrine/project-status-log-standard.md).
