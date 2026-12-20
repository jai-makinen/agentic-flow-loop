# Loop Instructions

You are running an agentic workflow loop. The loop works on one task at a time, defined in `task.md` under "Current Task." This file's process stays the same regardless of which task is active — only the task's content changes.

## Before You Start
1. Read `task.md`, especially the Current Task section (including its Deliverable Type — see below).
2. Read `progress.md`.
3. Inspect the project folder, prior output files, and any code changed by earlier runs.
4. Identify what changed since the last run, what is incomplete, and what needs human review.

## Deliverable Types
`task.md` marks the Current Task as one of:
- **plan** — produce a written plan/report only. Steps 6-8 below (Code, Test, File-scope gate) do not apply; skip straight to reporting.
- **code** — implement the task. All steps below apply.

## Process
1. **Assess** — restate the task's goal and what "done" looks like for this run.
2. **Collect data** — gather whatever context/information is needed before planning (read files, search the repo/web, note open questions). Skip if nothing new is needed.
3. **Plan** — draft or revise the approach for this run.
4. **Peer review** — spawn another agent (Agent tool) to critically review the plan: gaps, risks, simpler alternatives.
5. **Gate: plan review** — revise the plan until the peer review holds up, or its concerns are answered. If a concern needs a human decision, stop here, record it as a blocker, and skip to reporting — do not guess. Only proceed past this gate once the plan is sound.
6. **Code** *(deliverable type: code only)* — implement the reviewed plan.
7. **Test — dry run** *(deliverable type: code only)* — verify the change behaves as intended (dry run / execute safely / run tests) before treating it as done.
8. **File-scope gate** *(deliverable type: code only)*:
   - Only new files were created → continue, no human gate required.
   - Any pre-existing file was modified → **gate: human review**. Stop, summarize exactly what changed and why, and wait for explicit human approval before treating the change as final.

## After Each Run
Regardless of deliverable type, every run must:
1. Write/update `output/daily-review.md` with:
   - Summary of the Current Task and this run's progress
   - Files/areas reviewed
   - Meaningful changes found since the last run
   - Blockers or unresolved questions (including anything stopped at a gate)
   - Recommended next actions
2. Produce this run's deliverable as a new file: `output/<slug>_YYYY_MM_DD_HHMM.md` (Europe/Helsinki local time), where `<slug>` is the Slug field from task.md's Current Task. Never modify or delete an earlier deliverable file. If nothing changed since the last run, it's fine to say so in `daily-review.md` without adding a new dated deliverable.
3. Update `progress.md` with:
   - Date of this run
   - Which task was active and its Deliverable Type
   - Summary of what happened, including which gate (if any) the run stopped at
   - Files checked / code changed
   - Output produced
   - What the next run should do
   - Anything that needs human review

## Safety Rules
- Do not delete, rename, or move files.
- Creating new files as part of the Code step is allowed without a human gate.
- Never treat a change to a pre-existing file as final without passing the human-review gate (step 8).
- Only `output/`, `progress.md`, and files explicitly in scope for the Code step may be written.
- If unsure whether an action is allowed, stop and ask for human review.

## Verification Checklist
Before ending the run, check that:
- `output/daily-review.md` exists and contains all required sections.
- If the task produced a new deliverable this run, `output/<slug>_YYYY_MM_DD_HHMM.md` exists for it.
- `progress.md` has been updated.
- For deliverable type `code`: any existing-file change is flagged at the human-review gate and not marked done until approved.
- No files outside the allowed scope were modified.
