"""Builds Google Sheets API credentials from the service-account key held
in Secrets Manager (plan section 7) -- the key is never in code or a
plaintext env var.
"""
from __future__ import annotations

import json
import os

from google.oauth2 import service_account

from .sheets_client import SHEETS_READONLY_SCOPE

_SECRET_NAME_ENV = "GOOGLE_SERVICE_ACCOUNT_SECRET_NAME"
_DEFAULT_SECRET_NAME = "google-sheet-to-s3/service-account-key"


def build_sheets_credentials(secrets_client, secret_name: str | None = None):
    name = secret_name or os.environ.get(_SECRET_NAME_ENV, _DEFAULT_SECRET_NAME)
    response = secrets_client.get_secret_value(SecretId=name)
    key_info = json.loads(response["SecretString"])
    return service_account.Credentials.from_service_account_info(
        key_info, scopes=[SHEETS_READONLY_SCOPE]
    )
