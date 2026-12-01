---
title: M3 Lighting Source Readiness v0.1
page_type: playbook
page_status: draft
domain_primary: mep-design
ai_role: prescriptive_standard
---

# M3 lighting source readiness

Use this gate when reconciling an inherited lighting design. For an authorized new design, document that design basis and the absence of an inherited scheme, then start from reviewed code requirements and project direction. Preliminary code-based geometry can proceed while fixture design is pending. Final assignments and load-dependent determinations use the reviewed fixture evidence.

## Source document readiness before functional-zone discovery

**PROC-M3-SOURCE-READINESS v0.1** checks the project source register and currently available drawings **before extracting/reconciling original MEP control groups and functional subzones**.

1. **Electrical lighting plan availability**: `available`, `missing`, or `unverified`. Record document ID, drawing sheet(s), revision and source location when available. If missing/unverified, request that the owner upload the applicable electrical lighting plan; retain a `source_document_missing` finding until addressed. Do not claim MEP circuit/switch intent was reviewed without it. This is a targeted owner request, not a reason to stop unrelated classification or M1/M2 intake.
2. **Controls-evidence completeness** (independent status): `not_reviewed`, `complete`, `partial`, or `ambiguous`. A present plan passes the **availability** gate even when control details are incomplete; inspect fixture switching letters/group notation, circuit/home-run markings, wall-switch/dimmer symbols and tags, sensor/control legends, keyed notes, schedules and referenced details to determine source intent. An electrical branch circuit is **not automatically** one independently switched/dimmed lighting group.
3. **Related documents**: Check fixture schedule, architectural/accepted room footprint evidence, window/glazing/elevation data as required by daylight-zone geometric derivation, and referenced controls specifications/details. Request a missing source **only if needed to resolve a specific requirement**; do not require a full architectural package where an accepted room register and electrical lighting plan supply sufficient evidence.
4. **Current single-plan scenario**: When the owner provides **only the electrical lighting plan**, mark `lighting_plan_available=available` and move to evidence extraction. Preserve unresolved fixture-schedule, circuiting, switch/group association, daylight geometry or code-basis questions as targeted findings—**do not hold the availability gate open or invent missing plans**.
5. **Pass-order**: classified Space/requirements -> source-readiness check -> source controls and daylight/functional-zone discovery -> endpoint sequence matching -> all-Space review/owner lock. If functional zoning cannot be established from the plan, return only the affected zones to source review; no global restart is required.

**Work product:** M3 Source Readiness Record (source ID/revision, `lighting_plan_available`, `source_control_intent_status`, observed symbols/circuit/group evidence, separately missing inputs, owner request and affected-Space/Light Point IDs). It is a review process contract; no unsupported project schema properties are implied.

## First-pass auxiliary-space inquiry

During Pass A classification/requirements, **identify and explicitly question all auxiliary/support Spaces**, including electrical and mechanical rooms, before selecting operating sequences. Ask about actual use/maintenance, hazards from loss of lighting, sensing limitations, continuous/emergency/security lighting and the appropriateness of automatic shutoff/manual control. Follow [the required first-pass questions and evidence record](room-classification-and-controls-review-playbook.md#step-1b--auxiliary-spaces-required-first-pass-m3-questions). Do not infer either an exemption or a safe automatic-OFF sequence from the room name; pending consequential answers keep affected direction provisional. Include this inquiry in the initial M3 owner review even if the rule engine raises no conflict; continue unaffected work.

## First-pass daylight qualification and fixture handoff

During the initial requirements/source review, identify relevant glazing, roof openings, overhangs and external obstructions and raise consequential missing-input questions. For the 2021 IECC path use [the daylight qualification procedure](iecc-2021-daylight-zone-review-v0.1.md): review each contribution, establish qualified extents, then evaluate lighting power and applicable exceptions. Record zone / not a zone / unresolved separately from daylight controls required / not required / unresolved. Preserve owner assertions as asserted, not measured. A daylight exclusion does not remove other code/source/owner dimming requirements. Carry the resulting fixture-group requirements into the post-M3 distributor request; reopen affected assignments and schedules when evidence changes. These are supervised review steps, not new canonical fields or automated geometry checks.
