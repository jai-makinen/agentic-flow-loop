"""Configuration lookup for the Google Sheet -> S3 pipeline.

Values are read from SSM Parameter Store in Lambda, with a fallback to
environment variables so the pipeline can be exercised locally/in tests
without AWS access. See plan section 4: sheet ID and tab are placeholders
until the business provides the real sheet.
"""
from __future__ import annotations

import os
from dataclasses import dataclass

from botocore.exceptions import ClientError

_SSM_PREFIX = "/google-sheet-to-s3"


@dataclass(frozen=True)
class Config:
    sheet_id: str
    sheet_tab: str
    bucket_name: str


def _get_parameter(ssm_client, name: str, env_fallback: str) -> str:
    try:
        response = ssm_client.get_parameter(Name=f"{_SSM_PREFIX}/{name}")
        return response["Parameter"]["Value"]
    except ClientError as exc:
        # Only a missing parameter is a legitimate reason to fall back to an
        # env var. Anything else (AccessDenied, throttling, ...) is a real
        # infra problem and must surface, not be masked as "env var missing".
        if exc.response.get("Error", {}).get("Code") != "ParameterNotFound":
            raise
        value = os.environ.get(env_fallback)
        if value is None:
            raise RuntimeError(
                f"Missing config: no SSM parameter '{_SSM_PREFIX}/{name}' and no "
                f"env var '{env_fallback}' set."
            ) from exc
        return value


def load_config(ssm_client) -> Config:
    return Config(
        sheet_id=_get_parameter(ssm_client, "sheet-id", "GOOGLE_SHEET_ID"),
        sheet_tab=_get_parameter(ssm_client, "sheet-tab", "SHEET_TAB_NAME"),
        bucket_name=_get_parameter(ssm_client, "bucket-name", "S3_BUCKET_NAME"),
    )
