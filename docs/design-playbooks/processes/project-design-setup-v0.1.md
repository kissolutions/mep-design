---
title: Project Design Setup
page_type: playbook
page_status: draft
---

# Project Design Setup

Start from the registered architectural sources and applicable background exports from [MEP Backgrounds Setup](../mep-design-lifecycle.md#mep-backgrounds-setup). Use playbook-qualified step IDs in status records.

| Step | Action | Completion |
| --- | --- | --- |
| S0 | Identify the project site and establish the jurisdiction and code basis using the procedure below. Start with the preliminary Charter and registered project sources. | CHARTER identifies the site. RECORDS identifies the responsible authorities and governing requirements for each applicable scope. Track unresolved items and the design work they affect in ISSUES. |
| S1 | Ask the PE which platform governs design authoring. Follow the AutoCAD or Revit workflow for that basis. Ask the PE for the Heat Load Basis and Photometrics Basis. | In the EDR CHARTER, record **CAD BASIS**, **HEAT LOAD BASIS**, and **PHOTOMETRICS BASIS** with the other initial project information. Add the labels in unused rows if absent. Record **None** when the PE confirms that a basis does not apply. Leave unknowns pending PE confirmation. |
| S2 | Set up the CAD working files when AutoCAD is the CAD Basis. Use the prepared backgrounds. The PE performs this step manually. | The PE confirms CAD setup is done. For a Revit design workflow, record this AutoCAD step as not applicable. |
| S3 | Incorporate the go-by material selected by the PE. Identify which portions apply to this project. | The applicable material is in the working set and its source is identifiable. |
| S4 | Initialize the applicable design schedules using the selected templates and go-bys. | Working schedule files are available for intake and later discipline work. |

The CAD Basis describes the working design platform. An architectural Revit model can supply backgrounds to an AutoCAD project.

| S5 | Populate the title block, code summary, applicable boxed notes and sizing or schedule notes from the project's CAD standards. | Check the drawing entries against the verified site and code records. Record the sheet, note or schedule reference so later changes can be traced. |

### S0 · Identify the site and governing authorities

1. **Locate the work.** Extract the project address, suite, building or parcel from the architectural cover sheet, site plan or title block. A project name, proposal or project email can establish enough location information to begin research before drawings arrive. Record the address and its source in CHARTER, distinguish the work site from contact addresses, and reconcile it when the governing drawings arrive. If there are multiple possible sites, keep the identification provisional.
2. **Identify who governs each scope.** Use the site to check official jurisdiction maps, permit portals and utility service-area or connection records. Record the agency or provider, responsibility, area served and supporting source for each applicable scope. Check building and trade permits, fire, health, water, wastewater and other serving utilities as applicable. A city may handle building permits while a county or utility district controls wastewater discharge. Verify each independently of the postal city.
3. **Verify the design criteria.** For each applicable discipline record the adopted code and edition, amendments, effective date and applicable permit-date basis. Check published local ordinances, agency design manuals, utility standards and permit application requirements. For food service, check plumbing, wastewater or pretreatment, and health requirements for grease interceptors. Capture the prescribed sizing method and inputs, minimum capacity, required schedule information or approval procedure where specified. Cite the document, revision and section. Carry unresolved criteria or conflicting sources into ISSUES for disposition before the affected sizing or design starts.
4. **Hand off the basis.** Summarize the site and governing authorities in CHARTER and link the detailed requirements and source evidence in RECORDS. Working-file preparation can proceed while research is open. Release code-dependent design for a scope once its site, authority and governing basis are verified. At S5 use those records to populate the project-specific fields of the standard drawing blocks. Enter final calculated sizes when the design inputs and calculations are available.

Hand off to [Project Design Intake](../mep-design-lifecycle.md#project-design-intake) for Charter reconciliation and full architectural space intake.
