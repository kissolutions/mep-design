# Engineering Data Register template

Draft v0.2, 2026-12-05. Copy [PROJECT_EDR_v0.2.xlsx](PROJECT_EDR_v0.2.xlsx) into approved project storage and record its project revision. This blank workbook replaces the OIL naming for new MEP project registers.

The EDR adds four simple registers from the controls PER format.

| Sheet | Purpose |
| --- | --- |
| SCOPES | Work boundaries, responsibilities, source basis and disposition |
| ISSUES | Findings, conflicts and their resolutions |
| RFI REGISTER | Questions, responses, authority and closure |
| RECORDS | Facts, requirements, assumptions, constraints, directives and decisions |

These are editable lists. The EDR has no work-package progress sheets, progress dashboards or automatic progress rollups. SCOPES omits the PER's percentage-progress column. Optional WP reference columns accept text when a larger project already has those identifiers. The PER-only WP dropdown is omitted. Source and related-record references are recorded in the four lists.

CHARTER opens with Basic Project Info, followed immediately by STAKEHOLDERS. Its role rows are owner, project coordinator, architect, MEP, structural, civil, GC, kitchen and others, then the financials client organization, contact and email. The MEP row names the MEP firm so single-discipline projects show their counterparts. CODE ANALYSIS holds the AHJ and code summary in taller rows. Codes starts with Building, Mechanical, Plumbing, Fuel Gas, Electrical, Energy Code, Fire Code and Life Safety Code as prompts. Complete each with the adopted code, edition and amendments, or mark it not applicable. OTHER STUFF records the go-by project and the background, CAD, heat load and photometrics bases. Existing workbooks can reuse their CONTACTS section in place. Custom project rows and sections can be added. It supplies project information to the [core Project Dashboard](https://github.com/kissolutions/knowledgebase_wikijs/tree/main/templates/project-dashboard). The full charter and engineering data remain in Excel.

SCOPES follows CHARTER so project context and work boundaries read together.

Design criteria are durable project statements, so they belong in RECORDS as Criterion or Requirement records with their source and authority. The former OIL Design Criteria sheet is renamed QC Criteria. It is a QC checklist built out over the project, against which the PE, designers and agents check the design. Each row names the category, the criterion to check, the result and its reconciliation, and who designed and who checked. A QC row can cite the RECORDS ID it checks.

The remaining starter sheets retain the former OIL roles for REQUIRED DOCS, CA, dropdown Ranges, Room Manifest and COMcheck inputs. Room Manifest retains the 37 existing header fields. COMcheck is a blank layout for project settings, areas, fixture definitions and assignments. The COMcheck importer requires remapping to this finalized EDR layout before use. Previously populated project workbooks remain in project storage. This release initializes new projects. v0.2 changes from v0.1: STAKEHOLDERS roles (project coordinator, MEP, financials client rows), retired contacts-awaiting-review and project-email rows, OTHER STUFF go-by and basis rows, Codes prompts, SCOPES moved second, and Design Criteria renamed QC Criteria. Existing v0.1 project workbooks stay in place; add missing labels in place.

The new blank was rebuilt from vetted generic labels, field headers and dropdown options. Project values, sample room/fixture assignments, service IDs, dates, hyperlinks and identifying metadata are cleared. The old RFI sheet is replaced by RFI REGISTER for new project copies. Review and map any historical RFI records explicitly when migrating an existing project.

[Release manifest](PROJECT_EDR_v0.2_manifest.json) records the source PER revision and file checksum. [Microsoft Excel for web smoke review](tests/EDR_v0.1_EXCEL_WEB_QA.md) passed on 2026-12-03 for the v0.1 layout. Desktop Excel review and a real-project pilot remain pending. Larger projects can designate an EDR and PER with explicit record authority when the extra structure becomes useful.

At setup and on new information, follow [Project Information Intake](../../docs/design-playbooks/processes/project-information-intake-v0.1.md). Use RECORDS for durable statements and decisions, ISSUES for consequential internal concerns, and RFI REGISTER only for PE-authorized formal external questions or notifications.
