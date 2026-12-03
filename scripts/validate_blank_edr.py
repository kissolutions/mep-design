"""Check the blank EDR starter and its four simple management registers."""
from pathlib import Path
import sys
from openpyxl import load_workbook

SHEETS = ['CHARTER', 'REQUIRED DOCS', 'Design Criteria', 'CA', 'Ranges',
          'Room Manifest', 'COMcheck', 'SCOPES', 'ISSUES', 'RFI REGISTER', 'RECORDS']
LISTS = ['SCOPES', 'ISSUES', 'RFI REGISTER', 'RECORDS']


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
                allowed = cell.column == 1
            elif sheet.title == 'Ranges':
                allowed = cell.row <= 8 and cell.column <= 4
            elif sheet.title in ['REQUIRED DOCS', 'Design Criteria', 'CA']:
                allowed = cell.row == 1
            elif sheet.title == 'Room Manifest':
                allowed = cell.row == 5 or cell.coordinate == 'B2'
            elif sheet.title == 'COMcheck':
                allowed = (cell.row in [5, 15, 21, 26] or cell.coordinate == 'B2'
                           or (cell.column == 2 and 6 <= cell.row <= 14))
            if not allowed:
                findings.append(f'{sheet.title}!{cell.coordinate}: populated project input')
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
    default = Path(__file__).resolve().parents[1] / 'templates/engineering-data-register/PROJECT_EDR_v0.1.xlsx'
    raise SystemExit(validate(Path(sys.argv[1]) if len(sys.argv) > 1 else default))
