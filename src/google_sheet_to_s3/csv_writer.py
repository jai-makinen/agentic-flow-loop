"""Converts Sheets API row data into CSV text (plan section 5)."""
from __future__ import annotations

import csv
import io
from typing import List


def rows_to_csv(rows: List[List[str]]) -> str:
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    for row in rows:
        writer.writerow(row)
    return buffer.getvalue()
