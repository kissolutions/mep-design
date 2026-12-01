---
title: MEP Room-to-Energy-Code Analysis v0.1
process_id: PROC-MEP-ROOM-ENERGY-CODE
version: "0.1"
page_type: playbook
page_status: draft
domain_primary: mep-design
ai_role: prescriptive_standard
decision_axes: [code_basis, classification, required_functions, source_controls]
---

# Room-to-Energy-Code analysis

This is the MEP producer for LV M3 Pass A. Invoke at I3–I4 to establish the design baseline and repeat at I8 with the reviewed fixture and zone data. Keep the OIL COMcheck project settings and target mapping in sync with this room analysis.

1. **Establish the project basis.** Record AHJ, adopted code/edition and amendments, project scope, project type and compliance path. Pin adopted source text and its effect on the scope. Use the parent guidance and selected edition for the review.
2. **Classify each Space by use.** Start from the architectural label and actual activity evidence. Evaluate possible Energy Code Space Types independently of building-code space type and occupancy group. Record area/enclosure, observed versus inferred classification, alternative candidates, and owner confirmation. Where the category or a threshold is uncertain, ask a focused question and verify the relevant measurement and allowance basis. A COMcheck activity is a separately reviewed mapping.
3. **Record requirements by control function.** For each included Space, identify applicable manual on/off, occupant-sensing behaviors, scheduling, light reduction, daylight and emergency interaction, plus the lighting power allowance basis as applicable. Record the exact requirement, exception or open question, rule locator and evidence. Review auxiliary/service spaces for actual use and maintenance, loss-of-light hazards, sensing limitations and required continuous/emergency/security service. Document why an exception applies before using it.
4. **Determine daylight status separately.** Record present, absent or unresolved for all Spaces. Keep opening qualification and extent separate from whether controls are required and from dimming required for other reasons. Identify the data needed to complete power/area checks and any resulting subzone requirement. Revisit affected determinations when code, openings or layout changes.
5. **Compare and resolve.** Record which source or designed function is documented, missing, ambiguous or not applicable. Record the review result per function, the proposed response and acceptance evidence. For design work, the requirements matrix is the starting point. Recheck after fixture wattage, zone geometry and control intent arrive. Check every lit Space for control direction and reconcile a Space with no direct fixtures as shared service, missing takeoff, intentionally unlit or excluded. Preserve separate review of proposed changes and deferred detailed parameters.
6. **Issue the Room-to-Energy-Code analysis.** For every Space carry its stable ID, confirmed type or open classification, code basis revision, evidence-backed area/enclosure, daylight disposition, per-function requirements/findings and reviewer. Each supported code requirement ends in a traceable zone/control input, reviewed exemption or open issue. Separate code rules from names and exact external flags used by COMcheck.

The [manifest exchange](../../interfaces/lighting-manifest-exchange.md) carries the downstream summary and review references. Keep the full requirements matrix, source citations and scope-limited acceptance in the project records. Use the [parent Room Classification and Lighting Controls Review](https://github.com/kissolutions/knowledgebase_wikijs/blob/a119fac2e4a30ca78c620ff7da1eefbf167e3beb/design-playbooks/room-classification-and-controls-review-playbook.md) and [M3 Lighting Controls Sequence Lifecycle](https://github.com/kissolutions/knowledgebase_wikijs/blob/a119fac2e4a30ca78c620ff7da1eefbf167e3beb/design-playbooks/m3-lighting-sequence-lifecycle-v0.1.md) for shared code-review and acceptance rules.
