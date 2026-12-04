---
title: Project Financial Startup Handoff
page_type: process
page_status: draft
---

# Project financial setup — S3

Process v0.1. The active `org-financials` domain owns financial procedures. Use [Financial Startup](https://github.com/kissolutions/org-financials/blob/main/docs/financial-startup.md) and its [function contracts](https://github.com/kissolutions/org-financials/blob/main/docs/function-contracts.md). This is a shared organization capability, independent of MEP.

1. Resolve the active organization configuration and current Project Payments working file. Reuse the existing project folder, source files and prior financial evidence. Do not recreate completed setup.
2. Locate the unique payment row for the requested project AND separately payable scope. Read its Sales Order column. A verified row with X satisfies the S3 register shortcut. Use source references only as temporary working information during the check, then delete the temporary material after disposition. Original source records stay in their existing systems. Return only success/failure to the project.
3. If the row, scope match or X is missing/ambiguous, or source access is unavailable, request `org-financials:financial-startup` with project/scope aliases and known references. Financials searches the proposal, project folder, ERP orders/lines and payment register; it handles missing-record requests and authorized corrections. Source unavailability is not proof that an order is absent.
4. Consume only the status-only result: Verified or Not Verified. S3 has no designated detailed-results space or retained report. Detailed findings and downloaded/extracted financial information are transient working material and must be deleted after disposition, including interrupted or failed checks. Preserve original proposals, payment registers and ERP records. Refresh the source row after an authorized financial update. Project RECORDS, status log and Project State Manifest receive only the success/failure status.
5. A Verified financial result makes this financial check satisfied. M1 still requires its folder/source evidence and project-lead acceptance. Do not overwrite milestone acceptance or mark the entire payment row Reconciled.
6. Engineering source intake/background work can proceed alongside this check. A financial finding blocks engineering only by explicit project-lead disposition. Do not impose a sequence-based invalidation on independent engineering work.

The register shortcut does not rerun full financial reconciliation. It trusts the organization-maintained Sales Order X for that uniquely reviewed scope. A full live Financial Startup result separately compares the proposal, selected confirmed order lines and payment fee.

External calls here mean an agent invokes the other domain's playbook/functions through the available authorized tools. No unattended cross-domain service dispatcher is implied.
