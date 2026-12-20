# Agentic Workflow Loop — Task Definition

This workspace runs one task at a time. See "Current Task" below for what is active now.

## Current Task
- Slug: `google_sheet_upload_to_s3`
- Deliverable Type: `code`
- Description: Implement the finalized plan (see `output/google_sheet_upload_to_s3_2026_09_26_2122.md`) to upload a Google Sheet to S3 programmatically, for a company operating in the AWS ecosystem: scheduled daily pull, timestamped snapshot history (no "latest" file), durability-first retention (storage-class transitions only, never delete), sheet ID/tab as a placeholder config value pending the office.
- Deliverable: working code implementing the plan, plus supporting config/docs as needed.

## Expected Output
Each run should produce or update:
- `output/daily-review.md` — progress report on the Current Task
- `output/<slug>_YYYY_MM_DD_HHMM.md` (Europe/Helsinki local time) — this run's deliverable (a plan document, or for `code` tasks, a written summary of the code changes made), e.g. `google_sheet_upload_to_s3_2026_09_26_2100.md`
- `progress.md`

## Scope
Claude may inspect files in this workspace and write report and deliverable files to the `output/` folder. For tasks with Deliverable Type `code`, Claude may also create or modify files in scope for the task, subject to the gates in `loop_instructions.md` (peer-review gate before coding; human-review gate before treating any existing-file change as final). Claude should never delete, rename, or move files.

## Precedence order
- run prompt
- loop_instructions.md
- task.md
- progress.md

## Changing the task
To switch tasks, replace the Current Task block above with a new Slug, Deliverable Type (`plan` or `code`), Description, and Deliverable. The next loop run picks it up automatically. Note the switch in `progress.md`.
