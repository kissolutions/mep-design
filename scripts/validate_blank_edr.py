"""Check the blank EDR starter and its four simple management registers."""
from pathlib import Path
import sys
from openpyxl import load_workbook

SHEETS = ['CHARTER', 'SCOPES', 'REQUIRED DOCS', 'QC Criteria', 'CA', 'Ranges',
          'Room Manifest', 'COMcheck', 'ISSUES', 'RFI REGISTER', 'RECORDS']
LISTS = ['SCOPES', 'ISSUES', 'RFI REGISTER', 'RECORDS']
# Charter labels in display order. Projects may add rows; the blank must keep these.
CHARTER_LABELS = [
    'PROJECT CHARTER', 'PROJECT NAME', 'PROJECT LOCATION', 'MAP LINK', 'PROJECT TAGS',
    'SQUARE FOOTAGE', 'PROJECT FOLDER', 'SLACK CHANNEL LINK',
    'STAKEHOLDERS', 'OWNER', 'PROJECT COORDINATOR', 'ARCHITECT', 'MEP', 'STRUCTURAL',
    'CIVIL', 'GC', 'KITCHEN', 'OTHERS', 'FINANCIALS CLIENT (ORGANIZATION)',
    'FINANCIALS CLIENT CONTACT', 'FINANCIALS CLIENT EMAIL',
    'CODE ANALYSIS', 'AHJ', 'CODES',
    'PROJECT SCOPE', 'OVERALL PROJECT SCOPE', 'M', 'P', 'E', 'T',
    'OTHER STUFF', 'GO-BY', 'BKGND BASIS', 'CAD BASIS', 'HEAT LOAD BASIS', 'PHOTOMETRICS BASIS']
RETIRED_CHARTER_LABELS = ['CONTACTS AWAITING PE REVIEW']
# Prompt text the blank carries in column B, keyed by Charter label.
CHARTER_DEFAULTS = {
    'CODES': 'Building\nMechanical\nPlumbing\nFuel Gas\nElectrical\nEnergy Code\nFire Code\nLife Safety Code',
}


def validate(path):
    book = load_workbook(path)
    findings = []
    if book.sheetnames != SHEETS:
        findings.append('Unexpected sheet set or order')
    if book._external_links:
        findings.append('External workbook links remain')
    for sheet in book:
        if sheet.sheet_state != 'visible':
            findings.append(f'{sheet.title}: hidden sheet')
        for cell in sheet._cells.values():
            if cell.hyperlink or cell.comment:
                findings.append(f'{sheet.title}!{cell.coordinate}: hyperlink or annotation')
            if cell.data_type == 'f':
                if '#REF!' in cell.value or '[' in cell.value:
                    findings.append(f'{sheet.title}!{cell.coordinate}: invalid or external formula')
                continue
            if cell.value is None:
                continue
            allowed = False
            if sheet.title in LISTS:
                allowed = cell.row <= 4
            elif sheet.title == 'CHARTER':
                label = str(sheet.cell(cell.row, 1).value or '').strip().upper()
                allowed = cell.column == 1 or (
                    cell.column == 2 and CHARTER_DEFAULTS.get(label) == cell.value)
            elif sheet.title == 'Ranges':
                allowed = cell.row <= 8 and cell.column <= 4
            elif sheet.title in ['REQUIRED DOCS', 'QC Criteria', 'CA']:
                allowed = cell.row == 1
            elif sheet.title == 'Room Manifest':
                allowed = cell.row == 5 or cell.coordinate == 'B2'
            elif sheet.title == 'COMcheck':
                allowed = (cell.row in [5, 15, 21, 26] or cell.coordinate == 'B2'
                           or (cell.column == 2 and 6 <= cell.row <= 14))
            if not allowed:
                findings.append(f'{sheet.title}!{cell.coordinate}: populated project input')
    labels = [str(c.value).strip().upper() for c in book['CHARTER']['A'] if c.value]
    if labels != CHARTER_LABELS:
        findings.append('CHARTER labels differ from the standard layout')
    for label in RETIRED_CHARTER_LABELS:
        if label in labels:
            findings.append(f'CHARTER retains retired row {label}')
    if any('Progress %' in str(c.value) for c in book['SCOPES'][4]):
        findings.append('SCOPES retains a percentage-progress field')
    for name in LISTS:
        if not book[name]['A4'].value:
            findings.append(f'{name}: missing record ID header')
        if not book[name].data_validations.dataValidation:
            findings.append(f'{name}: missing list validation')
    if book['Room Manifest'].max_column != 37:
        findings.append('Room Manifest header width changed')
    if book.properties.creator != 'KIS Solutions':
        findings.append('Unexpected document creator')
    print('PASS' if not findings else 'FAIL', Path(path).name)
    for finding in findings:
        print('  -', finding)
    return int(bool(findings))


if __name__ == '__main__':
    default = Path(__file__).resolve().parents[1] / 'templates/engineering-data-register/PROJECT_EDR_v0.2.xlsx'
    raise SystemExit(validate(Path(sys.argv[1]) if len(sys.argv) > 1 else default))
