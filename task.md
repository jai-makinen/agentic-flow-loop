# Agentic Workflow Loop — Task Definition

This workspace runs one task at a time. See "Current Task" below for what is active now.

## Current Task
- Slug: SAA_C03_1
- Deliverable Type: plan
- Description: Requestor is studying for AWS Certified Solutions Architect - Associate certificate exam. The effort is to server as learning aid.
  Prepare a set of questions in AWS certificate exam style: https://aws.amazon.com/certification/certified-solutions-architect-associate/, cite the AWS documentation each answer is grounded in. log covered topics to "Coverage" section in progress.md
  I've studied only for a week, please limit the scope to IAM, and fundamentals of networking, EC2, S3, CloudFormation: even though that's very narrow scope but to begin with.   
-spawn another agent to review the question and answer candidate(s) to
-align with SAA-style scenario with an architecture trade-off, content and scope
-spawn another agent to validate the answer candidates 
-if applicable compare cross-vendor exam style for question, answer ideas 

## Expected Output
Each run should produce or update:
- `output/daily-review.md` — progress report on the Current Task
- `output/<slug>_YYYY_MM_DD_HHMM.md` (Europe/Helsinki local time) — this run's deliverable (a plan document, or for `code` tasks, a written summary of the code changes made), e.g. `google_sheet_upload_to_s3_2026_09_26_2100.md`
- `progress.md`

## Scope
AI tool may inspect files in this workspace and write report and deliverable files to the `output/` folder. For tasks with Deliverable Type `code`, AI tool may also create or modify files in scope for the task, subject to the gates in `loop_instructions.md` (peer-review gate before coding; human-review gate before treating any existing-file change as final). AI tool should never delete, rename, or move files.

## Precedence order
- run prompt
- loop_instructions.md
- task.md
- progress.md

## Changing the task
To switch tasks, replace the Current Task block above with a new Slug, Deliverable Type (`plan` or `code`), Description, and Deliverable. The next loop run picks it up automatically. Note the switch in `progress.md`.
