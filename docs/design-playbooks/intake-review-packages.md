---
title: MEP Intake Review Packages
page_type: playbook
page_status: draft
domain_primary: mep-design
---

# M1 and M2 intake review packages

Use these forms for review PDFs when the project uses PDF markup. The [Revit Space Intake](processes/revit-space-intake-v0.1.md) can establish room acceptance from the model schedule, IFC review and registered views. When a PDF is composed from model-derived records, retain that source basis.

| Package | Front sheets | Plan review |
| --- | --- | --- |
| M1 Room Boundaries | Room ID, known source number/name, level, area/basis, nesting, notes and open items | Current editable room boundaries and text |
| M2 Lighting Takeoff | Original fixture schedule, Light Point IDs grouped by fixture type, reconciled counts, Room and Lighting by Space views, and findings | Frozen M1 room graphics and text as flattened references beneath current editable M2 graphics, approved labels and type marks |

Pin the governing source/model, geometry and issue revisions, reviewer, accepted scope and open findings. Repeat headers across legible pages. Include scale/basis and page references where available. Carry the [check-area and nesting note](m1-m2-beta-review.md#area-status-and-mandatory-front-sheet-note) in both packages. Rounding for display leaves source quantities and engineering calculations at their recorded precision.

## Frozen prior steps and current-step editing

Preserve the frozen M1 issue and its live master and annotation register. Flatten the inherited shapes, fills, text and applicable properties in a downstream copy, below the current M2 markup. Include each retained component once. In the issue record pin the exact prior revision and map each component to its page and layer. The M2 register covers active M2 annotations. To change approved inherited content, review the change in its live master, issue a newly identified source revision and regenerate the downstream reference.

Where the editor supports it, use individually controllable reference layers and verify popup properties on the saved PDF. Check the reference's appearance, layers and popups separately from current-step edit/save/readback. For an internal review copy with a known popup limitation, identify the source register and the actual carrier of reference IDs and disclose the omitted popup behavior. Keep the live master for later editing. Inspect the actual PDF for duplicate live inherited marks, missing reference geometry and affected source visibility.

For programmatic layer assembly, the reference component uses a Form XObject per page with its own resources and an optional-content group. Preserve original indirect page-content streams and guard graphics-state changes. Register the reference and background optional-content groups. Verify the saved file in the intended viewer. The intake playbook documents the output behavior and leaves PDF authoring/flattening to the selected tooling.

## Light Points

M1 uses an editable circular anchor plus the approved ID in separate live text. Use 4 pt text at native PDF scale and 1 pt text margins. Apply the [live label profile](live-freetext-form-h.md) when authoring or normalizing FreeText. Keep geometry and display text separately linked to the persistent object ID. When legibility needs a scoped exception, record the change and verify it on the saved plan. Additional source information remains in metadata and registers.

M2 keeps separate layer controls for fixture representations, approved IDs and exact fixture type marks. Use consistent type colors with a legend and preserve source visibility. The graphic is centered on the accepted anchor and its Subject carries the Light Point ID and exact fixture type mark, separated by one space. Type-grouped review schedules preserve approved point names. Preserve annotation identities and type the source information independently of the display location.

Use this component in three forms when the review requires them:

| Form | Light Point representation |
| --- | --- |
| Full / Live | Editable type-colored graphics, approved ID text and exact fixture-type text |
| Flattened | The full visible content flattened on the appropriate layers, with selected properties popups verified as applicable |
| Abridged | Graphic reference with its identity/type metadata, omitting the separate visible ID/type text |

Verify independent anchor and label edits, saved appearance, font/size/color, box dimensions, margins, IDs and registration. Reconcile any editor-specific appearance or readback problem before accepting the affected output. Refer to [Visual-Spatial Extraction](visual-spatial-extraction.md) for containment and source correspondence.

## Finalized Room Map for the First Package

Use accepted live fillable closed footprints. Reconcile any replacement annotation to the same Space ID and geometry. Keep only the current primary footprint per area. Use separate room text where source labels do not adequately identify the room. Include the name, ID and available source number. A later code-type field may read TBD until reviewed. Room properties preserve source room type, building-code space type/group, energy-code space type and description independently.

| Room-map category | Color family |
| --- | --- |
| Enclosed rooms | Blue |
| Corridors, halls and circulation tracking Spaces | Green |
| Open activity or common areas | Ruddy orange |
| Multi-level atriums or open-to-above areas | Violet |
| Service voids and confirmed excluded or no-lighting areas | Gray |
| Exterior areas | Wine or burgundy |

Use outlines and lighter low-opacity fills. Prefer gray for confirmed gray-status context, then exterior, open-to-above, circulation, open activity and ordinary enclosure. Unknown categories receive neutral presentation and a finding if material. Record the actual scope/condition independently of the color. Where helpful include checked area and nesting in the schedule. Keep overlays legible beneath text and fixture marks. When the same Space appears at several levels, preserve the actual occupied/served level and one physical area/load basis.

The full room form contains geometry and text. A flattened reference retains the visible content and verified room properties as applicable. An abridged reference retains the room shapes and supported properties and omits visible room text. M2 uses the full-information flattened M1 reference.

## Review and issue

Compare rendered source and saved markup for coverage, count, arrangement and individual geometry. Check live annotation/register identities, page map and editable boundaries. Verify earlier frozen components separately. Present one consolidated review with scoped exceptions. Use the [M1 gate](../validation/space-intake-reconciliation.md) and [M2 owner review](../../templates/m2-user-review-checklist.md) before recording acceptance.
