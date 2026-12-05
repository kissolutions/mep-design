---
title: MEP Project Information Intake
page_type: playbook
page_status: draft
---

# PROC-MEP-INFORMATION-INTAKE v0.1

Use at project setup, I1 Project Charter Setup, and whenever new or revised information arrives. This procedure routes source information into the EDR and identifies affected engineering work. The room, lighting and equipment playbooks continue to govern their detailed extraction and verification.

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

## I1 · Project Charter Setup

Start with the preliminary Charter and source inventory assembled during project setup. Follow these steps in order. The workbook displays Basic Project Info first so readers can identify the project at a glance.

### I1.1 · Identify stakeholders

Collect names and email addresses from the proposal, transmittals and project-related Gmail messages. Include shared or project-specific addresses. Show the organization when it is already evident. Combine repeat appearances of the same address and keep distinct addresses visible.

Hand the numbered list to the PE in the conversation, with the source of each entry. Do not write unreviewed contacts into the workbook. The PE names the STAKEHOLDERS row for each entry. File each contact in that row as name, organization, email and phone where known. Use the standard rows: owner, project coordinator, architect, MEP, structural, civil, GC, kitchen, others, and the financials client organization, contact and email. Enter only the firm name in the MEP row. Add a row only when the PE directs it. Leave unassigned contacts out of the Charter and keep asking for them during later intake. Intake can continue while the list awaits the PE.

For existing EDRs, add missing standard labels in place. Keep commercial terms, financial references and links to financial correspondence in the private finance context.

### I1.2 · Establish basic project information and identify the site

Read the architectural cover sheet, title blocks and site plan alongside correspondence about this project from the identified stakeholders. Populate CHARTER with the project name, work-site address (including building or suite), map link and square footage. Record the source sheet and revision or email date and sender. Identify which building, tenant area or phase the square footage covers. Distinguish the work site from billing and contact addresses.

A project name, intersection, parcel or project email can provide a provisional site before drawings arrive. Preserve the source and reconcile it against the architectural set. An ambiguous location can support preliminary research. Confirm the parcel or service location before adopting site-specific requirements.

### I1.3 · Identify authorities having jurisdiction and establish the code basis

Use the work-site address or parcel to check the following responsibilities. For each applicable row, record the office or provider under its actual local name, its responsibility at the site and the official source that confirms coverage. Use jurisdiction maps, permit portals and utility service or connection records. Several rows may name the same organization. Verify coverage for each responsibility independently.

| Responsibility | Intake lookup |
| --- | --- |
| Building permitting and plan review | Start with the city. Look for the office that reviews construction plans and issues permits, including departments called Building Permitting, Building Construction or Development Services. Verify that it serves the parcel and identify which trade permits it handles. If the city has no reviewing department or the parcel is outside its jurisdiction, check the county and verify who performs review there. Keep the reviewer unresolved if the available evidence does not establish one. |
| Wastewater | Identify the sewer service provider and the office responsible for pretreatment or discharge approval if different. For foodservice, check its grease-interceptor requirements. |
| Fire Marshal | Identify the fire prevention or Fire Marshal’s office responsible for fire plan review at the site. |
| Health Department | Check the responsible health plan-review office only for foodservice projects, including restaurants and convenience stores with foodservice. Mark this row not applicable when the project has no foodservice scope. If the scope is unclear, confirm it during Charter intake. |
| Electrical utility | Identify the electric distribution utility serving the site and locate its service requirements. |
| Water authority | Identify the potable-water provider serving the site and locate its connection requirements. Verify water service separately from wastewater service. |

**Verify the design criteria.** For each applicable discipline record the adopted code and edition, amendments, effective date and applicable permit-date basis. Check published local ordinances, agency design manuals, utility standards and permit application requirements. For food service, check plumbing, wastewater or pretreatment, and health requirements for grease interceptors. Capture the prescribed sizing method and inputs, minimum capacity, required schedule information or approval procedure where specified. Cite the document, revision and section. Record each verified criterion in RECORDS as a Criterion or Requirement record. Add a QC Criteria row when the design must be checked against it. Carry unresolved criteria or conflicting sources into ISSUES for disposition before the affected sizing or design starts.

Summarize the authorities by scope and the applicable codes under CHARTER’s CODE ANALYSIS. Link each entry to its source-backed requirement in RECORDS. Release code-dependent design for each scope once its site, authority and governing criteria are verified. Use those records to fill the standard title block, code summary, boxed notes and sizing or schedule notes. Include sheet or note references and enter calculated sizes once the inputs and calculations are available.

On later intake, compare new address, parcel, permit and utility evidence with the accepted basis. Trace changes through affected calculations, drawing notes and schedules using the reconciliation method below.

## Intake method

1. Read the current Project Status Log, adopted source revisions and protected decisions. Register the incoming file, conversation or observation with its date/revision, origin, locator and authority in the existing project inventory. Identify the scope covered and any unavailable sources.
2. Read the supplied information and compare it with the current records. Consult the available drawings, schedules, notes, specifications, product evidence and previously recorded answers before treating a question as unresolved. Preserve both source references when evidence conflicts.
3. Update supported project context in CHARTER and scope boundaries in SCOPES. Keep an unresolved value explicit. Project-specific Charter fields can be added without changing the shared manifest schema.
4. Capture durable statements in RECORDS with their Record Type, Atomic Statement, Applies To IDs, Source IDs or precise source locators, Authority / Binding Basis, confidence and review state as applicable. An assumption remains an Assumption until its disposition is supported. Capture an owner instruction as a Directive or Decision with the actual authority and scope.
5. Resolve straightforward corrections within the authorized task. For a consequential gap, conflicting input or decision that cannot be resolved from the available evidence, create or update an ISSUES row. Explain what is known, the competing evidence, the proposed resolution or next check, and which work may be affected. A blank optional field alone supplies no reason to open an Issue.
6. Apply the RFI escalation rule below. Reuse an existing Issue or RFI when the incoming information addresses the same concern. Preserve independent Issue and RFI dispositions and cross-reference their IDs in the available notes/remarks fields.
7. Publish a What changed synopsis and a What may be impacted synopsis, including potential effects that still need confirmation. Locate the first meaningful change to project data and record New Info at that scope. Assess other playbooks' inputs, assumptions, calculations and outputs, then record Impacted with reasons where appropriate. A changed calculation can require a rerun while a checked device selection remains suitable. Independent work retains its recorded progress.
8. Save the EDR and affected work products, update the adopting project's Project State Manifest and reconcile registered file observations. Regenerate the dashboard and update the Project Status Log with revisions, open questions and the next action. Keep the assessed synopsis with its source revisions and date. The local-file adapter currently supplies file-level findings; the agent or PE supplies the engineering assessment.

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
