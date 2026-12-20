"""Dry-run tests: everything is mocked, no real Google/AWS calls are made.

These exist because there are no real credentials available to test
against the live APIs -- see README.md for what still needs a
real-credential smoke test before the first production run.
"""
from __future__ import annotations

from unittest.mock import MagicMock

import pytest
from botocore.exceptions import ClientError

from google_sheet_to_s3 import handler
from google_sheet_to_s3.s3_writer import build_object_key
from google_sheet_to_s3.sheets_client import _quoted_range


def _parameter_not_found():
    return ClientError(
        error_response={"Error": {"Code": "ParameterNotFound", "Message": "not found"}},
        operation_name="GetParameter",
    )


def _make_ssm_client():
    """Every parameter lookup misses SSM, forcing the env-var fallback path."""
    ssm_client = MagicMock()
    ssm_client.get_parameter.side_effect = _parameter_not_found()
    return ssm_client


def _make_sheets_service(rows):
    sheets_service = MagicMock()
    sheets_service.spreadsheets.return_value.values.return_value.get.return_value.execute.return_value = {
        "values": rows
    }
    return sheets_service


@pytest.fixture(autouse=True)
def _config_env(monkeypatch):
    monkeypatch.setenv("GOOGLE_SHEET_ID", "sheet123")
    monkeypatch.setenv("SHEET_TAB_NAME", "Sheet1")
    monkeypatch.setenv("S3_BUCKET_NAME", "test-bucket")


@pytest.fixture(autouse=True)
def _no_real_sleep(monkeypatch):
    monkeypatch.setattr("google_sheet_to_s3.retry.time.sleep", lambda _seconds: None)


def test_success_uploads_expected_csv_and_key():
    rows = [["a", "b"], ["1", "2"]]
    sheets_service = _make_sheets_service(rows)
    s3_client = MagicMock()
    ssm_client = _make_ssm_client()

    result = handler.lambda_handler(
        {}, None, sheets_service=sheets_service, s3_client=s3_client, ssm_client=ssm_client
    )

    assert result["status"] == "ok"
    assert result["row_count"] == 2

    put_call = s3_client.put_object.call_args.kwargs
    assert put_call["Bucket"] == "test-bucket"
    assert put_call["Key"].startswith("raw/sheet123/Sheet1/")
    assert put_call["Key"].endswith(".csv")
    assert put_call["Body"] == b"a,b\r\n1,2\r\n"


def test_retry_recovers_from_one_transient_sheets_failure():
    sheets_service = MagicMock()
    sheets_service.spreadsheets.return_value.values.return_value.get.return_value.execute.side_effect = [
        RuntimeError("transient network error"),
        {"values": [["a"]]},
    ]
    s3_client = MagicMock()
    ssm_client = _make_ssm_client()

    result = handler.lambda_handler(
        {}, None, sheets_service=sheets_service, s3_client=s3_client, ssm_client=ssm_client
    )

    assert result["status"] == "ok"
    assert s3_client.put_object.call_count == 1


def test_persistent_sheets_failure_raises_and_never_writes_to_s3():
    sheets_service = MagicMock()
    sheets_service.spreadsheets.return_value.values.return_value.get.return_value.execute.side_effect = (
        RuntimeError("still down")
    )
    s3_client = MagicMock()
    ssm_client = _make_ssm_client()

    with pytest.raises(RuntimeError, match="still down"):
        handler.lambda_handler(
            {}, None, sheets_service=sheets_service, s3_client=s3_client, ssm_client=ssm_client
        )

    s3_client.put_object.assert_not_called()


def test_quoted_range_escapes_tab_names_with_spaces_and_quotes():
    assert _quoted_range("Sheet1") == "'Sheet1'"
    assert _quoted_range("My Tab") == "'My Tab'"
    assert _quoted_range("O'Brien") == "'O''Brien'"


def test_build_object_key_uses_utc_path_segments():
    from datetime import datetime, timezone

    now = datetime(2026, 9, 27, 2, 5, tzinfo=timezone.utc)
    assert build_object_key("sheet123", "Sheet1", now=now) == "raw/sheet123/Sheet1/2026/09/27/0205.csv"
