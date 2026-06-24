"""
Toplanan kayıtları hem CSV'ye hem de paylaşılabilir formatlı Excel'e yazar.
Müşteriye genelde Excel teslim edilir; CSV makine-dostu yedek olarak durur.
"""

import csv
import os

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

import config

HEADER_FILL = PatternFill("solid", fgColor="1F3864")
HEADER_FONT = Font(color="FFFFFF", bold=True, size=11)
THIN = Side(style="thin", color="D9D9D9")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def _ensure_dir():
    os.makedirs(config.DATA_DIR, exist_ok=True)


def write_csv(records):
    _ensure_dir()
    keys = [k for k, _ in config.FIELDS]
    with open(config.OUT_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore")
        w.writeheader()
        for r in records:
            w.writerow(r)


def write_xlsx(records):
    _ensure_dir()
    wb = Workbook()
    ws = wb.active
    ws.title = "Leads"

    headers = [label for _, label in config.FIELDS]
    keys = [k for k, _ in config.FIELDS]

    for col, label in enumerate(headers, start=1):
        c = ws.cell(row=1, column=col, value=label)
        c.fill, c.font = HEADER_FILL, HEADER_FONT
        c.alignment = Alignment(horizontal="center", vertical="center")
        c.border = BORDER
    ws.freeze_panes = "A2"

    for i, r in enumerate(records, start=2):
        for col, key in enumerate(keys, start=1):
            ws.cell(row=i, column=col, value=r.get(key, "")).border = BORDER

    # sütun genişlikleri
    for col, key in enumerate(keys, start=1):
        longest = max([len(str(r.get(key, ""))) for r in records] + [len(headers[col - 1])])
        ws.column_dimensions[get_column_letter(col)].width = min(max(longest + 2, 12), 40)

    wb.save(config.OUT_XLSX)


def export(records):
    write_csv(records)
    write_xlsx(records)
    return config.OUT_CSV, config.OUT_XLSX
