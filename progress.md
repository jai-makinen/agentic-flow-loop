# Loop Progress

## Next Run Should
- Produce a second question set for the current task `SAA_C03_1` (AWS Certified Solutions Architect - Associate study aid, Deliverable Type: `plan`), broadening scope beyond the initial five topic areas (e.g. add RDS, Lambda, containers, or high-availability design) as study progresses; bump the slug suffix (e.g. `SAA_C03_2`).
- Each question must include answer options plus a reasoning for each answer choice, with every answer grounded in cited AWS documentation.
- Follow the loop process: assess → collect data → plan → spawn a peer agent to review the Q&A candidates for AWS exam style/scope → spawn a second agent to validate the answer candidates → gate: plan review.
- Write the question set to a new deliverable `output/<slug>_YYYY_MM_DD_HHMM.md` (Europe/Helsinki time), update `output/daily-review.md`, and log covered topics in the "Coverage" section of this file.

## Coverage
- 2026-12-20 SAA_C03_1: IAM (policy evaluation/explicit Deny; roles & instance profiles vs long-term credentials, pre-signed URLs), networking fundamentals (public-subnet reachability, security groups vs NACLs, NAT gateway for private subnets), EC2 (EBS vs instance store durability), S3 (versioning + lifecycle on noncurrent versions), CloudFormation (change sets) — 7 questions in `output/SAA_C03_1_2026_12_20_1014.md`


## Last Run
- Date: 2026-12-20 10:14 EET (first run on SAA_C03_1)
- Task active: `SAA_C03_1`, Deliverable Type: `plan`
- Summary: Produced the first question set (7 questions) in AWS SAA-C03 exam style, scoped to IAM and fundamentals of networking, EC2, S3, CloudFormation. Followed the loop process: drafted candidates, spawned a peer agent for style/scope review (caught 3 fixable issues: duplicated correct pair in Q2, A/C ambiguity in Q3, implicit joint-goal constraint in Q6) and a second agent to validate answers against AWS docs (all 7 correct answers confirmed, all URLs authoritative, plus a cross-vendor style note). Passed the plan-review gate after revisions. No blockers; no human-review gate triggered (plan deliverable, new files only).
- Files checked: `task.md`, `progress.md`, `loop_instructions.md`, `note-prompt.md`, prior `output/*.md`
- Output produced: `output/SAA_C03_1_2026_12_20_1014.md` (new deliverable), `output/daily-review.md` (overwritten), `progress.md` (this update)
- Next run: second question set broadening scope beyond the initial five topic areas (slug `SAA_C03_2`).
- Needs human review: none.

## Last Run (previous)
- Date: 2026-09-27 21:12 EEST (run 6 of the day)
- Task active: `google_sheet_upload_to_s3`, Deliverable Type: `code` (switched from `plan` this run)
- Summary: Implemented the Lambda application code (Sheets fetch → CSV → S3 put, plan section 10 steps 1-3) against the finalized v2 plan, with mocked dry-run tests. Followed the new loop process end to end: self-reviewed the implementation plan, then had another agent peer-review the actual code, which caught and led to fixing 4 real issues (missing real-client construction in `handler.py`, an overly broad exception handler masking real SSM errors in `config.py`, an unquoted Sheets API range in `sheets_client.py`, and one dead constant). Ran `pytest tests/` (5/5 pass) as the dry-run/test step. All files touched were new, so the file-scope human-review gate did not trigger.
- Files checked: `task.md`, `progress.md`, `output/google_sheet_upload_to_s3_2026_09_26_2122.md`, `loop_instructions.md`
- Output produced: `output/daily-review.md` (overwritten), `output/google_sheet_upload_to_s3_2026_09_27_2112.md` (new deliverable — code summary), `src/google_sheet_to_s3/*.py`, `tests/*`, `requirements.txt`, `requirements-dev.txt`, `.gitignore`, `README.md`, `progress.md` (this update)

## Current Status
- Active task: `SAA_C03_1` — AWS Certified Solutions Architect - Associate study aid (Deliverable Type: `plan`). First run complete (2026-12-20): 7 exam-style questions delivered in `output/SAA_C03_1_2026_12_20_1014.md`, covering IAM, networking, EC2, S3, CloudFormation fundamentals. Next run should broaden scope (slug `SAA_C03_2`).
- Superseded: `google_sheet_upload_to_s3` (archived in `task_old.md`). Its Lambda application code is implemented and dry-run tested, but infrastructure as code (bucket, IAM, EventBridge rule, CloudWatch alarms) was never built and is no longer the active task.

## Decisions Made
- 2026-12-20 (human): Switched the Current Task from `google_sheet_upload_to_s3` to `SAA_C03_1` — a study aid for the AWS Certified Solutions Architect - Associate exam producing sets of 5-7 exam-style questions (Deliverable Type: `plan`). The S3 task is archived in `task_old.md`; its infrastructure-as-code work remains undone but is no longer the active task.
- 2026-09-27 (loop, run 6): Implemented the Lambda application code for `google_sheet_to_s3` (fetch → CSV → S3 put, retry, config, credentials) with mocked dry-run tests, per the finalized plan. Infrastructure as code (bucket/IAM/EventBridge/alarms) deferred to a later run.
- 2026-09-27 (human): Switched `google_sheet_upload_to_s3` from Deliverable Type `plan` to `code` — the plan in `output/google_sheet_upload_to_s3_2026_09_26_2122.md` is now finalized enough to implement. This supersedes the 2026-09-26 "plan only" decision below. Updated `task.md`'s Description/Deliverable to describe implementing that plan rather than proposing one.
- 2026-09-27 (human): Rebuilt `loop_instructions.md` into a generic assess → collect data → plan → peer review → gate (plan review) → code → test (dry run) → gate (human review, existing-file changes only) workflow, per the sequence sketched in `flow.txt`. Added a `Deliverable Type` field (`plan` or `code`) to `task.md` so the loop knows whether the Code/Test/file-scope-gate steps apply. This is a mechanics-only change: the current task's Deliverable Type is set to `plan`, and its plan-only scope is unchanged.
- 2026-09-26 (human): The output folder is `output/` (singular).
- 2026-09-26 (human): The report filename uses a hyphen: `daily-review.md`.
- 2026-09-26 (human): Filenames are lowercase (`task.md`, `progress.md`).
- 2026-09-26 (human): Deleted `output/daily_review.md`, and fixed line 13 of `loop_instructions.md`.
- 2026-09-26 (human): Authorized a per-run result file in `loop_instructions.md`, with pattern `output/<slug>_YYYY_MM_DD_HHMM.md` (Europe/Helsinki local time).
- 2026-09-26 (human): Fixed the broken parentheses in `loop_instructions.md`'s result-file rule.
- 2026-09-26 (human): Retired the `project-review` task. Adopted `google_sheet_upload_to_s3` as the sole Current Task, with a written-plan-only deliverable.
- 2026-09-26 (loop, run 4): Delivered the first plan draft (v1), comparing scheduled pull vs. event-driven push.
- 2026-09-26 (human): Answered the v1 open questions — daily freshness is enough, timestamped history is enough (no "latest" file), purpose is durability (not privacy), and the exact sheet name isn't known yet (use a placeholder).
- 2026-09-26 (loop, run 5): Delivered the refined v2 plan, finalizing on scheduled pull, dropping the event-driven option, reframing retention around durability, and treating the sheet identity as a pending placeholder.

## Do Not Repeat
- Do not re-flag the run 1–3 path, filename, and result-file conflicts. They are resolved.
- Do not modify or delete any existing `output/project_review_*.md` (old task) or `output/google_sheet_upload_to_s3_*.md` (current task) file. Each run adds a new deliverable only.
- Do not revive the `project-review` task unless a human explicitly asks.
- Do not re-ask whether the deliverable should be a plan or buildable code — decided (2026-09-27): implement as code, building on the finalized v2 plan.
- Do not re-propose the event-driven push architecture as the primary design, or re-ask about upload frequency — daily/scheduled-pull is decided.
- Do not re-add an S3 lifecycle deletion/expiration rule to the plan — retention is meant to be indefinite (durability goal), with storage-class transitions only, not deletion.
