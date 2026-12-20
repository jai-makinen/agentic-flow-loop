"""Wraps the Google Sheets API v4 values().get() call.

Auth is via a service account (plan section 7): the sheet is shared
view-only with the service account's email, so no write scope is needed.
"""
from __future__ import annotations

from typing import List

SHEETS_READONLY_SCOPE = "https://www.googleapis.com/auth/spreadsheets.readonly"


def _quoted_range(sheet_tab: str) -> str:
    """Quote the tab name per A1 notation rules. Always quoting (rather than
    only when a space/special character is detected) is the safer default,
    and doubling embedded single quotes is required by that syntax."""
    return "'{}'".format(sheet_tab.replace("'", "''"))


def fetch_sheet_rows(sheets_service, sheet_id: str, sheet_tab: str) -> List[List[str]]:
    result = (
        sheets_service.spreadsheets()
        .values()
        .get(spreadsheetId=sheet_id, range=_quoted_range(sheet_tab))
        .execute()
    )
    return result.get("values", [])
