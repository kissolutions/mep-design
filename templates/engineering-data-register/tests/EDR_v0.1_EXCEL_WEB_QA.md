# EDR v0.1 Microsoft Excel for web smoke review

Date: 2026-12-03. Result: passed the checks below.

Tested an independent copy of `PROJECT_EDR_v0.1.xlsx` in Microsoft Excel for the web using synthetic data. Original SHA-256: `bb13cda485153fb7bd5923e4ceb583cd184134356e1d8a2bc65d11f4747aab0a`. The distributed blank master was not edited during this review.

| Check | Observed result |
| --- | --- |
| Open workbook | Editing view opened with all 11 worksheets and no repair prompt |
| Charter area to COMcheck | CHARTER B6 = 4000 yielded COMcheck C12 = 4000; zero remained 0; clearing B6 yielded blank C12 with the formula retained |
| Room area formula | Room Manifest F6 = 123 yielded S6 = 123 with its formula retained |
| RECORDS dropdown | Record types included Need, Fact, Requirement, Constraint, Criterion, Assumption, Directive, Decision and Finding; Fact selected |
| ISSUES dropdown | open, answered, closed, deferred and superseded available; open selected |
| RFI REGISTER dropdown | Open, Submitted, Answered, Closed and Cancelled available; Open selected |
| SCOPES dropdown | in_scope, interface_only, adjacent_context, excluded and unresolved available; in_scope selected |
| Frozen headers | SCOPES rows 1–4 stayed visible after navigating to A150 |
| Save/reopen | Reloaded workbook without a repair prompt; RECORDS B5 retained Fact |

This is a representative Microsoft web-engine smoke test, not exhaustive verification of every formula or validation rule. Desktop Excel, print pagination, PDF export, a real-project pilot and version-specific desktop behavior remain untested. Scripted structural and blank-template checks are recorded separately. No workbook defect was observed in the checks above.

Synthetic populated review copies remain separate from the blank release. Do not initialize a project from a populated QA copy. No account identifiers, private links or client data are included in this report.
