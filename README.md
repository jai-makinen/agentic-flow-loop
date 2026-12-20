# google_sheet_to_s3

Lambda that pulls a Google Sheet daily and writes a timestamped CSV
snapshot to S3. Implements the design in
`output/google_sheet_upload_to_s3_2026_09_26_2122.md`.

## What's here
- `src/google_sheet_to_s3/` — the Lambda application code.
- `tests/` — dry-run tests. Everything (Sheets API, S3, SSM) is mocked;
  no real Google or AWS credentials exist in this environment, so nothing
  has been run against the live services yet.

## Configuration
Read from SSM Parameter Store, falling back to an environment variable
if the parameter is missing (useful for local/dry-run testing):

| Value | SSM parameter | Env var fallback |
|---|---|---|
| Google Sheet ID | `/google-sheet-to-s3/sheet-id` | `GOOGLE_SHEET_ID` |
| Sheet tab/range | `/google-sheet-to-s3/sheet-tab` | `SHEET_TAB_NAME` |
| S3 bucket name | `/google-sheet-to-s3/bucket-name` | `S3_BUCKET_NAME` |

The Google service-account key is read from Secrets Manager (never a
plaintext env var), secret name `google-sheet-to-s3/service-account-key`
by default, overridable via `GOOGLE_SERVICE_ACCOUNT_SECRET_NAME`.

The sheet ID/tab are still placeholders — the business hasn't provided
the real sheet yet (plan section 4/11). No code change is needed once
they do: just update the SSM parameters.

## Running tests
```
python -m venv .venv
.venv/Scripts/activate   # or: source .venv/bin/activate
pip install -r requirements-dev.txt
pytest tests/
```

## What's NOT done yet
- Infrastructure as code (S3 bucket + lifecycle rules, IAM role, EventBridge
  Scheduler rule, CloudWatch alarms) — plan section 10, steps 4-7. This run
  only implements the Lambda application code.
- A real-credential smoke test. Everything here is verified with mocks;
  before relying on the schedule, run it once against a real (test) Google
  Sheet and a real S3 bucket per plan section 10, step 8.
- The real sheet ID/tab, pending the office (plan section 11).
