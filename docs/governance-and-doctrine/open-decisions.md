---
title: MEP Design Open Decisions
page_type: governance
page_status: draft
---

# Open decisions

## IFC export setups

Compare these options against the first pilot. Record settings, sizes, room and equipment coverage, and which architectural or MEP model supplies each record. Check GUID stability on repeated exports and across revisions.

| Option | Scope | Trade-off |
| --- | --- | --- |
| One full export | Rooms, equipment and other model content | One configuration and a larger file |
| One setup per purpose | Separate spatial and equipment exports | Smaller files and more settings to maintain |
| Rooms first | Export room geometry for I2 and decide the equipment export later | Starts room intake while E1 needs a subsequent equipment source |

S7 and S10 describe information needs. The export decision determines whether one file or several cover them.

## Seven Revit room-intake decisions from Tab 1

All seven proposals remain open. The current workflow establishes the location of the MEP lifecycle and the role of the project data space. The draft Revit process stays in `mep-design` for review while its long-term home is considered.

| Decision | Draft suggestion | Evidence or question for review |
| --- | --- | --- |
| Where should the process live? | Put the shared Revit process in the parent knowledgebase and the workflow in `mep-design`. | Identify actual consumers and who owns the shared process. |
| Where are missing Rooms or Spaces added? | Use Spaces in the KIS MEP model bounded by the architectural link. | Confirm the handoff and survival of additions across architect revisions. |
| Can Revit intake meet LV M1 without live PDF polygons? | Add an explicit LV Revit variant and generate a room map only when needed. | Verify LV's live polygon and annotation-register gate before claiming equivalence. |
| Which `area_basis` applies? | Use `measured` with a Revit boundary note for calculated areas. Consider `source_document` for architect-labeled areas. | Review semantics and report the area basis each consumer uses. |
| Which Revit area boundary location applies? | Start with wall finish for an LV comparison. | Compare with the applicable area basis and load-model requirements. |
| Which coordinate frame applies? | Trial the Revit internal origin in feet with one frame per level. | Validate units, offsets, rotations and registered sheet overlays. |
| Where are room corrections made? | Treat the spreadsheet as a derived view and correct Revit or the designated room records. | Confirm the edit and regeneration path, including the existing OIL workbook and its consumer. |

## Owner direction already recorded in the workflow

The repo is `mep-design` with package-local milestone progression M1–M6. Energy-code room and subzone requirements start before design. Zone and subzone rules follow the LV model, and fixture evidence joins for calculations. Final design deliverables are native CAD or Revit. The Project Status Log belongs in the archivable project data space. The project lead chooses the go-by, and the agent locates it by partial project and client name. Start the datasheet search in `KIS Engineering/EQ Library`.
