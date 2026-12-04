---
title: MEP Project Information Intake
page_type: playbook
page_status: draft
---

# PROC-MEP-INFORMATION-INTAKE v0.1

Use at project setup, I1 Charter intake, and whenever new or revised information arrives. This procedure routes source information into the EDR and identifies affected engineering work. The room, lighting and equipment playbooks continue to govern their detailed extraction and verification.

## Working records

Identify the project's authoritative EDR workbook and revision. Use its CHARTER, SCOPES, ISSUES, RFI REGISTER and RECORDS sheets. Existing OIL files can remain the authoritative working copy while their records are mapped explicitly into the EDR format. Preserve existing identifiers, decisions and source references during adoption.

| Information | Destination and treatment |
| --- | --- |
| Project identity, contacts, jurisdiction and broad project context | CHARTER. Preserve custom project rows and sections. |
| Work boundaries, responsibilities, inclusions, exclusions and unresolved scope | SCOPES. Record source basis and disposition. |
| Durable facts, requirements, constraints, assumptions, directives and decisions | RECORDS. Use the appropriate Record Type and cite the evidence and authority. |
| Consequential uncertainty, conflicting evidence or a finding needing engineering disposition | ISSUES. Record affected IDs, background, evidence, owner, priority and the next useful action. |
| PE-authorized formal external question or coordination notification | RFI REGISTER. Reference its originating Issue and the PE authorization. |
| Routine drafting correction or ordinary remaining work | Correct it within authorized scope or record the next action with the working deliverable or Project Status Log. |

Room, fixture and equipment attributes belong in their applicable engineering tables or manifests. Use RECORDS for the durable statements and decisions needed to interpret them. Link an existing record instead of creating a new row for every repeated value or every field in a schedule.

## Intake method

1. Read the current Project Status Log, adopted source revisions and protected decisions. Register the incoming file, conversation or observation with its date/revision, origin, locator and authority in the existing project inventory. Identify the scope covered and any unavailable sources.
2. Read the supplied information and compare it with the current records. Consult the available drawings, schedules, notes, specifications, product evidence and previously recorded answers before treating a question as unresolved. Preserve both source references when evidence conflicts.
3. Update supported project context in CHARTER and scope boundaries in SCOPES. Keep an unresolved value explicit. Project-specific Charter fields can be added without changing the shared manifest schema.
4. Capture durable statements in RECORDS with their Record Type, Atomic Statement, Applies To IDs, Source IDs or precise source locators, Authority / Binding Basis, confidence and review state as applicable. An assumption remains an Assumption until its disposition is supported. Capture an owner instruction as a Directive or Decision with the actual authority and scope.
5. Resolve straightforward corrections within the authorized task. For a consequential gap, conflicting input or decision that cannot be resolved from the available evidence, create or update an ISSUES row. Explain what is known, the competing evidence, the proposed resolution or next check, and which work may be affected. A blank optional field alone supplies no reason to open an Issue.
6. Apply the RFI escalation rule below. Reuse an existing Issue or RFI when the incoming information addresses the same concern. Preserve independent Issue and RFI dispositions and cross-reference their IDs in the available notes/remarks fields.
7. Publish a What changed synopsis and a What may be impacted synopsis, including potential effects that still need confirmation. Locate the first meaningful change to project data and record New Info at that scope. Assess other playbooks' inputs, assumptions, calculations and outputs, then record Impacted with reasons where appropriate. A changed calculation can require a rerun while a checked device selection remains suitable. Independent work retains its recorded progress.
8. Save the EDR and affected work products, update the adopting project's Project State Manifest and reconcile registered file observations. Regenerate the dashboard and update the Project Status Log with revisions, open questions and the next action. Keep the assessed synopsis with its source revisions and date. The local-file adapter currently supplies file-level findings; the agent or PE supplies the engineering assessment.

## Identify the project contacts

Read the proposal addressee and organization, project transmittal and available project correspondence. Search authorized Gmail across sent and received messages by project address, aliases and known participants. Open matching conversations, including separate kickoff or authorization threads. Verify the project and scope from the actual message and relevant attachment. A forwarded chain or CC can include people from another job.

Draft a short list for the PE with each person's name, organization, email address, proposed role and basis (for example, proposal addressee or kickoff sender). Include shared and project-specific mailboxes and identify which party uses each. Treat the proposal addressee as the initial financial-client candidate. A consultant forwarding a proposal, an architect directing work and an owner using a job-specific mailbox can have different roles.

Use CHARTER’s **CONTACTS AWAITING PE REVIEW** for unresolved identities. The PE confirms the financial client (the party billed), its contact and address, and the owner, architect and other relevant roles. One person can hold several roles. Record confirmed identities in the corresponding Charter fields and project-specific addresses with their role. For existing EDRs, add missing labels in unused Charter rows without overwriting project-specific entries. If email access or role evidence is incomplete, record the gap for PE review and continue intake. Keep commercial terms, financial references and links to financial correspondence in the private finance context.

## RFI escalation

The default home for an unresolved engineering concern is ISSUES. Missing information, a validation finding or uncertainty encountered by an agent does not automatically create an RFI entry or draft.

The PE decides whether a concern warrants a formal external question or notification. An RFI may request a decision from the party holding the authority, address conflicting external direction, or formally notify another party of a consequential coordination, access or schedule concern. The answer can remain within the engineering team's responsibility when an external notification is appropriate.

The agent can recommend escalation in the Issue's Notes, including the intended recipient, question or notification and why it matters. Create the RFI only after the PE authorizes it, or under an existing explicit project instruction covering that type of escalation. Record the authorization and originating Issue ID in the RFI's Remarks and link the RFI ID back to the Issue. A previously received external RFI is registered as source correspondence with its origin and existing status.

Write each RFI around one question or notification, with the background and source references the recipient needs. Keep internal options and working deliberations in ISSUES and RECORDS. Recording or drafting an RFI does not authorize sending it externally. Use the project's separately authorized communication route.

Keep routine questions, source research and drafting corrections in their appropriate working context. Continue unaffected engineering work while a consequential question is awaiting disposition. An answered RFI can supply evidence for a RECORDS decision and Issue resolution. Confirm that the response addresses the Issue's affected scope before closing it.

The internal Issue and PE-authorized external RFI distinction is adapted from the [controls issue/RFI guidance](https://github.com/kissolutions/controls-engineering/blob/4ce25f0f93f866d5cddbc83dbcea94a9fb9d7053/docs/org-standards/klutch/issues-and-rfis.md).

## Intake review

Before handoff, check the following against the scope actually reviewed.

- Durable facts and decisions have the appropriate record type, source and authority. Repeated information points to the existing record.
- Consequential conflicts and unknowns are resolved or assigned an Issue with affected scope and a useful next action.
- Each newly generated RFI has an originating Issue, a stated external purpose and recorded PE authorization or applicable standing instruction.
- Routine drafting work and internal-only questions have retained their working context.
- What changed and What may be impacted include known and potential effects, with source revisions and uncertainty visible.
- The saved register, workflow states, dashboard and Project Status Log identify the current work and any incomplete reconciliation.

These are review instructions for the agent or PE. A passing file-structure check alone establishes no engineering acceptance.
