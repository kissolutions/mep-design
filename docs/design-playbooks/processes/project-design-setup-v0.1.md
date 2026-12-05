---
title: Project Design Setup
page_type: playbook
page_status: draft
---

# Project Design Setup

Start from the registered architectural sources and applicable background exports from [MEP Backgrounds Setup](../mep-design-lifecycle.md#mep-backgrounds-setup). Use playbook-qualified step IDs in status records.

| Step | Action | Completion |
| --- | --- | --- |
| S1 | Ask the PE which platform governs design authoring. Follow the AutoCAD or Revit workflow for that basis. Ask the PE for the Heat Load Basis and Photometrics Basis. | In the EDR CHARTER, record **CAD BASIS**, **HEAT LOAD BASIS**, and **PHOTOMETRICS BASIS** with the other initial project information. Add the labels in unused rows if absent. Record **None** when the PE confirms that a basis does not apply. Leave unknowns pending PE confirmation. |
| S2 | Set up the CAD working files when AutoCAD is the CAD Basis. Use the prepared backgrounds. The PE performs this step manually. | The PE confirms CAD setup is done. For a Revit design workflow, record this AutoCAD step as not applicable. |
| S3 | Incorporate the go-by material selected by the PE. Identify which portions apply to this project. | The applicable material is in the working set and its source is identifiable. |
| S4 | Initialize the applicable design schedules using the selected templates and go-bys. | Working schedule files are available for intake and later discipline work. |
| S5 | Prepare the applicable title block, code summary, boxed notes and sizing or schedule notes from the CAD standards. | Standard blocks are in the working set with project-specific entries pending I1 verification. |

The CAD Basis describes the working design platform. An architectural Revit model can supply backgrounds to an AutoCAD project.

Hand off the registered sources and preliminary Charter to [Project Design Intake I1 · Project Charter Setup](project-information-intake-v0.1.md). I1 owns site identification and authority research and supplies the verified basis for the prepared drawing blocks.
