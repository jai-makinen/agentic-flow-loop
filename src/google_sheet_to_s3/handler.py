"""Lambda entry point: fetch the sheet, convert to CSV, upload to S3.

Wires together config, sheets_client, csv_writer, s3_writer and retry
per the finalized plan (output/google_sheet_upload_to_s3_2026_09_26_2122.md).
On persistent failure (retries exhausted) this raises, so Lambda reports
the invocation as failed and the DLQ/CloudWatch alarms from plan
section 8 can act on it -- failures must not be swallowed here.
"""
from __future__ import annotations

import json
import logging
from typing import Any

from .config import load_config
from .csv_writer import rows_to_csv
from .google_auth import build_sheets_credentials
from .retry import call_with_retry
from .s3_writer import put_csv_snapshot
from .sheets_client import fetch_sheet_rows

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


def _log_event(**fields: Any) -> None:
    logger.info(json.dumps(fields))


def _build_real_clients():
    """Real Lambda invocations call lambda_handler(event, context) with no
    injected clients, so build them from boto3/google-api-python-client here.
    Tests always inject all three clients and never hit this path."""
    import boto3
    from googleapiclient.discovery import build as build_google_service

    ssm_client = boto3.client("ssm")
    s3_client = boto3.client("s3")
    secrets_client = boto3.client("secretsmanager")
    credentials = build_sheets_credentials(secrets_client)
    sheets_service = build_google_service("sheets", "v4", credentials=credentials, cache_discovery=False)
    return sheets_service, s3_client, ssm_client


def lambda_handler(event, context, *, sheets_service=None, s3_client=None, ssm_client=None):
    """Entry point. `sheets_service`/`s3_client`/`ssm_client` are injectable
    for testing (dry runs use mocks and never reach `_build_real_clients`)."""
    if sheets_service is None or s3_client is None or ssm_client is None:
        real_sheets_service, real_s3_client, real_ssm_client = _build_real_clients()
        sheets_service = sheets_service or real_sheets_service
        s3_client = s3_client or real_s3_client
        ssm_client = ssm_client or real_ssm_client

    config = load_config(ssm_client)
    _log_event(event="run_start", sheet_id=config.sheet_id, sheet_tab=config.sheet_tab)

    try:
        rows = call_with_retry(
            lambda: fetch_sheet_rows(sheets_service, config.sheet_id, config.sheet_tab),
            operation="sheets_fetch",
        )
        csv_body = rows_to_csv(rows)
        key = call_with_retry(
            lambda: put_csv_snapshot(s3_client, config.bucket_name, config.sheet_id, config.sheet_tab, csv_body),
            operation="s3_put",
        )
    except Exception as exc:
        _log_event(event="run_failed", sheet_id=config.sheet_id, error=str(exc))
        raise

    _log_event(event="run_succeeded", sheet_id=config.sheet_id, s3_key=key, row_count=len(rows))
    return {"status": "ok", "s3_key": key, "row_count": len(rows)}
