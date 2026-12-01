---
title: COMcheck Interior Lighting Project Build v0.1
process_id: PROC-MEP-COMCHECK-BUILD
version: "0.1"
page_type: playbook
page_status: draft
domain_primary: mep-design
ai_role: prescriptive_standard
decision_axes: [project_identity, first_pass_import, targeted_reconciliation]
---

# COMcheck interior lighting project build

Operate I12 from reviewed OIL, room and lighting records. This procedure incorporates the project-tested COMcheck skill draft (revision 4) and its reimport finding. The [manifest handoff](../../interfaces/lighting-manifest-exchange.md#comcheck-inputs) is a new adapter boundary. Its first live use requires a read-only comparison and disposable import/update trial against the actual scripts, XML template and selected code profile.

## Select the project

1. Read the intended project name in the OIL COMcheck tab. Check the project calculation folder for prior exports and reports, then search COMcheck by distinct name fragments through the read-only discovery workflow (for example `comcheck_exists.py project-exists --contains`). Present candidates deduplicated by project ID and record the selected target. Record the returned full name and target project ID separately from any historical project ID.
2. Reconcile project setup, each building area, activity types, room areas, fixture definitions, assignments and controls against the reviewed records. Compare code edition, jurisdiction, method and exceptions to the approved project code basis. From the manifest handoff, use the exact supported activity and control values verified for this project. A track-light fixture requires separate configuration verification and manual review.
3. Record the target project ID and project-scoped mappings for building area ID/key, room ID and distinct interior lighting space ID, fixture schedule entry ID/key, and assignment ID. Use stable OIL/manifest identifiers to index the mapping, including an assignment discriminator where a room and mark have different verified controls. Display names and COMcheck keys are evidence and identifiers with separate roles.

## First-time build

1. For a confirmed new project, feed the reviewed handoff to the existing native XML workflow after verifying its field mapping. Create one XML file with project setup, Building Areas, activity spaces, fixture definitions and fixture assignments, with only verified controls. Compare it to the reviewed input tool output before upload. Use the XML layout and enums tested for the selected COMcheck profile.
2. In COMcheck Web, import it from **My Projects**. The tested workflow creates a new draft even when the title and a Building Area key match an existing project. Use the returned ID for subsequent reads and writes.
3. Read back by ID and compare setup, building/room areas and classifications, fixture definitions, per-assignment quantities and watts, controls including confirmed-off values, and aggregate watts. Record returned IDs and write `X` in **First pass** only after verification. If creation succeeded with discrepancies, retain the target ID and continue with targeted reconciliation. M5 records the artifact and verification basis.

## Existing project and retry

Use a fresh read and a pre-write snapshot for the selected ID. Compare stable IDs and show approved add/update/remove decisions and collateral assignments before writes. Use absolute desired quantities and skip matches. Create definitions before assignments, remove approved assignments before removing a shared definition, and verify cascading effects of room deletion. Normalize API fields only where the update schema and reviewed pilot evidence support it. Keep the readback, verify target changes and unaffected IDs/controls/totals, and reopen the Web project if the UI is showing stale controls.

A saved target ID is the resume point after an incomplete first pass. Keep source snapshots and current selected IDs in project storage. Mark historical IDs separately. The pilot covered first import, idempotent quantity updates, reversible additions, per-assignment controls, and duplicate creation on reimport. No project-specific pilot files belong in the domain package.
