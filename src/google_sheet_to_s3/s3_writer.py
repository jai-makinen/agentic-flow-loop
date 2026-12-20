"""Builds the S3 key and writes the CSV snapshot (plan section 5).

Layout: raw/<sheet-id>/<tab>/<YYYY>/<MM>/<DD>/<HHMM>.csv
Every run writes a new object; nothing is ever overwritten or deleted
here (retention/lifecycle is a bucket-level policy, not this code's job).

Timestamps are UTC to match the plan's UTC-based EventBridge cron
(section 3), so the path segments line up with the schedule.
"""
from __future__ import annotations

from datetime import datetime, timezone


def build_object_key(sheet_id: str, sheet_tab: str, now: datetime | None = None) -> str:
    now = now or datetime.now(timezone.utc)
    return (
        f"raw/{sheet_id}/{sheet_tab}/"
        f"{now:%Y}/{now:%m}/{now:%d}/{now:%H%M}.csv"
    )


def put_csv_snapshot(s3_client, bucket_name: str, sheet_id: str, sheet_tab: str, csv_body: str) -> str:
    key = build_object_key(sheet_id, sheet_tab)
    s3_client.put_object(Bucket=bucket_name, Key=key, Body=csv_body.encode("utf-8"))
    return key
