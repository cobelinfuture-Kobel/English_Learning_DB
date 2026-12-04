# English Grammar Project Governance

## 1. Primary Goal

The current primary objective of the English Grammar track is to build the English Grammar A1 / A1+ learning system.

All design decisions, data modeling, validators, generated artifacts, and implementation tasks must be evaluated against this objective.

A task should only be accepted if it contributes directly or indirectly to the English Grammar learning system.

## 2. Core Scope

This track focuses on:

- A1 / A1+ grammar authority
- Cambridge / CEFR-aligned grammar progression
- sentence pattern mapping
- grammar-tagged practice items
- validator-driven grammar checks
- source-grounded and traceable learning materials
- local/private practice output when applicable

This track must not expand into unrelated systems unless explicitly approved.

Deferred systems include:

- full ReadingV1 system
- full Writing system
- full Listening system
- full Speaking system
- adaptive learner engine
- commercial worksheet export
- public GitHub Pages learning site

## 3. Progress Tracking Policy

Every completed task must explicitly report its contribution to the English Grammar system.

Progress must be measured by system readiness, not by the number of completed tasks.

Each task must update this progress block:

```text
English Grammar System Progress

Grammar Authority ............ NOT_STARTED / IN_PROGRESS / PARTIAL / COMPLETE
Pattern Authority ............ NOT_STARTED / IN_PROGRESS / PARTIAL / COMPLETE
Question / Practice Contract . NOT_STARTED / IN_PROGRESS / PARTIAL / COMPLETE
Validation Layer ............. NOT_STARTED / IN_PROGRESS / PARTIAL / COMPLETE
Practice Generation .......... NOT_STARTED / IN_PROGRESS / PARTIAL / COMPLETE
Practice Export .............. NOT_STARTED / IN_PROGRESS / PARTIAL / COMPLETE
CI / Readback Sync ........... NOT_STARTED / IN_PROGRESS / PARTIAL / COMPLETE
Production Readiness ......... NOT_STARTED / IN_PROGRESS / PARTIAL / COMPLETE
```

Each completed task must also report:

- what changed
- why it matters for the English Grammar system
- which files were modified or created
- which tests or validators passed
- remaining blockers
- next shortest task

## 4. CI / GitHub Actions Readback Policy

GitHub Actions CI is the primary remote validation evidence for this track.

A task is not considered fully synced unless the GitHub Actions workflow has completed successfully.

When CI evidence is available, the final readback must include:

```text
CI Readback

workflow status = completed
workflow conclusion = success
test command = PASS
test exit code = 0
working tree = clean, if confirmed
```

If CI passes, use:

```text
ENGLISH_GRAMMAR_STATUS = PASS_CI_SYNCED_AND_CLEAN
```

Do not use:

```text
PASS_LOCAL_SYNCED_AND_CLEAN
```

unless the evidence comes only from local execution and GitHub Actions was not used.

If local tests pass but GitHub Actions has not been checked, use:

```text
ENGLISH_GRAMMAR_STATUS = PASS_LOCAL_ONLY_CI_NOT_VERIFIED
```

If GitHub Actions fails, use:

```text
ENGLISH_GRAMMAR_STATUS = FAILED_CI_ACTIONS
```

If no test command is applicable because the task is documentation-only, use:

```text
ENGLISH_GRAMMAR_STATUS = DOCS_ONLY_CI_NOT_VERIFIED
```

and record the reason no test command was run.

## 5. Required Task Response Format

Every implementation, design scan, QA, fullfix, or closeout task in this track must use this structure.

### 5.1 Current State

```text
Epic ID:
[English Grammar epic ID]

Sub-task ID:
[Current sub-task only]

Data Sources:
[List exact files, specs, prompts, or authority sources used]

Deliverable:
[Exact artifact or code change expected from this task]
```

### 5.2 Core Execution

```text
Only execute the current sub-task.

Do not implement future tasks.
Do not expand scope.
Do not introduce unrelated UI, reading, writing, listening, speaking, or adaptive features unless explicitly approved.
```

### 5.3 Gate & Distance Update

```text
Gate Metrics:
[PASS / FAIL] GitHub write or artifact update completed
[PASS / FAIL] Validator or test passed, if applicable
[PASS / FAIL] GitHub Actions CI completed successfully, if available
[PASS / FAIL] No out-of-scope expansion

Distance Vector:
Total remaining tasks:
Current sub-task status:
English Grammar System Progress:
```

### 5.4 Next Shortest Step

```text
NEXT_SHORT_STEP:
[One and only one next task]

唯一執行動作:
[The exact next command, prompt, or file to create]
```

## 6. Anti-Scope-Creep Rule

Each conversation must complete one clearly defined milestone.

The project must not expand from English Grammar A1 / A1+ into a full four-skill learning platform unless the operator explicitly changes the epic.

Future systems may be documented as deferred, but they must not block the current English Grammar milestone.

This policy inherits the project-wide task expansion control policy in `docs/governance/PROJECT_TASK_EXPANSION_CONTROL_POLICY.md`.

## 7. Development Principle

When multiple implementation choices exist, choose the option that improves:

- grammar correctness
- CEFR / Cambridge alignment
- traceability
- validator coverage
- queryability
- CI-verifiable output
- long-task continuity

## 8. Default Closeout Template

Use this closeout template when finishing a task:

```text
1. Current State
Epic ID:
Sub-task ID:
Data Sources:
Deliverable:

2. Core Execution
Files inspected:
Files changed:
Scope control:

3. Gate & Distance Update
GitHub write/artifact update:
Validator/test result:
GitHub Actions CI:
No out-of-scope expansion:
ENGLISH_GRAMMAR_STATUS:
English Grammar System Progress:

4. Next Shortest Step
NEXT_SHORT_STEP:
唯一執行動作:
```

## 9. Standing Operator Authorization — GPT-6.2 (Unit01–24)

Authorization ID: `A1FS-V1-U01-U24-GPT62-OPERATOR-20261202`

On 2026-12-02 the operator approved GPT-6.2 for subsequent review and revision of
all English Grammar Unit01 through Unit24. This is a standing model authorization,
not an instruction to regenerate every unit or automatically publish any change.

- GPT-6.2 is the default content author/reviser and semantic/pedagogical reviewer
  for subsequent work in this scope, including new candidates supported by
  research, official CEFR/Cambridge standards, linguistic authority, approved
  teaching materials, or actual learning evidence.
- No separate model-change approval is required for each of these 24 units.
  Existing unit-specific model pins and review fields must be migrated explicitly
  within the affected approved milestone, with regression tests and CI; do not
  bypass a validator or silently substitute a model name.
- Preserve historical GPT-5.6 authorship and review evidence as historical
  evidence. Record the actual author/reviewer and the current content identity
  or version digest for new reviews. A changed item cannot inherit an old PASS.
- Every substantive revision must record the original deficiency, traceable
  evidence, purpose, prerequisite and stage fit, proposed modification,
  measurable acceptance and impact on existing validated architecture.
- Review existing material first. Keep satisfactory material; fix demonstrated
  gaps without unnecessary new systems, duplicate assets, or wholesale rewriting.
  Retain canonical identity, lineage, and cumulative prerequisite boundaries
  except where a separately justified and validated change requires otherwise.
- Model authorization is not canonical admission, learner-effectiveness proof,
  independent-review proof, permission for Python to author protected English,
  authorization for A2/A2+ unlock, or a waiver of any existing scope, semantic,
  vocabulary, answerability, validation, promotion, or CI gate.
- Continue one approved milestone at a time. Use the existing canonical
  production chain and GitHub readback requirements. Future units need their
  own exact authority inputs and acceptance evidence before implementation
  or release; do not infer their completion from the standing authorization.

The existing hashed canonical-content production policy and artifact receipts
are unchanged by this model authorization. The Unit05 Canonical96 successor
review contract is the first bounded application; subsequent units adopt the
same principles through their existing contracts rather than creating a
parallel course or a second canonical authority.

## 10. Standing Meeting Record and Active Audit — Unit01–24

Authorization: operator request that every handoff be recorded and actively
audited, followed by approval to implement the proposed V1 workflow on
2026-12-04. This governs future work rounds in this track; it is not permission
to regenerate units, promote content, or operate asynchronously.

### 10.1 Roles and workflow

Use GPT-6.2 for the developer, recorder and auditor passes, recording the actual
model if a pass cannot use the authorized model. The roles may be performed
sequentially by the same assistant; do not claim separate agents or independent
third-party review when none occurred.

1. Read relevant existing meeting entries, current task authority, approvals,
   source versions and acceptance evidence.
2. Execute only the approved current milestone under the existing scope policy.
3. Append the round record, including failures and blocked/read-only outcomes.
4. Audit the new record and the actual work against relevant historical decisions
   and evidence, including prior rejected or superseded designs.
5. Correct demonstrable record errors and resolve current-task blockers within
   existing authorization; re-audit affected evidence. Other findings are
   classified and deferred or referred for approval.
6. Persist the record in the existing docs/meetings location on the appropriate
   authorized branch/PR; read it back and verify content and version. Include the
   commit or link in the handoff. Record failure honestly if persistence fails.
7. Issue the existing closeout with one NEXT_SHORT_STEP and mainline distance.
   Do not declare success when a required gate is blocked.

Each substantive round gets a stable unique ID, date (actual time if known),
task/scope, source pointers and relevant historical IDs, operator decisions
versus proposals, implementation and artifact versions, actual test/CI/content
and learner-evidence statuses, findings, correction trail, deferred items and
next step. No duplicate log for progress-only messages inside the same round.
For subsequent corrections append an entry referring to the original ID,
old claim, replacement, reason, evidence and disposition; preserve original
approval and failed evidence. Mark superseded proposals SUPERSEDED, not deleted.
Do not copy private learner data or raw private artifacts to the repository.

### 10.2 Audit dimensions

| ID | Check |
| --- | --- |
| AUD01 | Pedagogical objective and evidence-based standardized curriculum |
| AUD02 | Prior operator decisions, approvals and contradictions |
| AUD03 | Traceable and applicable research/authority evidence |
| AUD04 | Grammar, semantics, naturalness, level and prerequisites |
| AUD05 | Actual intended teaching/assessment function, not just item counts |
| AUD06 | Applicable cross-unit lessons and existing approved contracts |
| AUD07 | Existing asset/function reuse; avoid duplicate development |
| AUD08 | Current milestone scope and expansion controls |
| AUD09 | Actual evidence: distinguish CI, renderer, human and learner outcomes |
| AUD10 | Record completeness, unique IDs, source accuracy, status and corrections |

For each applicable check record PASS, FAIL, BLOCKED, NOT_VERIFIED or N/A with
a brief reason and evidence. NOT_VERIFIED is not PASS; N/A requires a reason.
A required unresolved check blocks only the affected milestone under existing
gates. Optional unresolved findings remain visible. Record counts only when
actually measured, otherwise UNKNOWN or N/A. No mandatory re-scan of all 167
historical pages; expand only for an evidenced conflict in current scope.

### 10.3 Correction authority and boundaries

Automatically repair proven missing/duplicate/inaccurate documentation with
traceable corrections, not silent revision of operator approvals. Identify
contradictions without inventing a resolution. Route verified current-task
code or teaching defects to the existing bounded FullFix process, retaining
all required content, semantic, authorization, CI and promotion gates.
Research suggestions are candidates until separately validated and approved
where required. Classify out-of-scope issues under the existing expansion
policy. Changes to the teaching objective, formal curriculum order, evaluation
standards, scope or publication authority require explicit operator approval.
The meeting register's PT-G entries are historical evidence and proposals,
not automatically binding machine contracts. No new agent platform, runtime,
scheduler, authority database, or blanket historical cleanup is authorized.

### 10.4 Required handoff fields

Append to the existing closeout, without replacing its gates:

```text
MEETING_RECORD = UPDATED / BLOCKED
MEETING_RECORD_READBACK = PASS / FAIL / NOT_VERIFIED
MEETING_RECORD_REF = [actual path/commit/link]
AUDITOR_MODEL = [actual model]
AUDIT_STATUS = PASS / FAIL / BLOCKED / NOT_VERIFIED
HISTORICAL_DECISION_CONFLICT = [count or UNKNOWN/N/A]
PEDAGOGICAL_DEFECTS = [count or UNKNOWN/N/A]
REPEATED_DEVELOPMENT = [count or UNKNOWN/N/A]
SCOPE_EXPANSION = [count or UNKNOWN/N/A]
AUTO_CORRECTED = [count or UNKNOWN/N/A]
REQUIRES_OPERATOR_APPROVAL = [count or UNKNOWN/N/A]
DEFERRED_FINDINGS = [count or UNKNOWN/N/A]
MAINLINE_DISTANCE = [actual remaining gates or UNKNOWN]
NEXT_SHORT_STEP = [one existing mainline task]
```

Use the existing docs-only status when no executable test applies; never
substitute historical CI for a new validation. Record the audited scope and
any limitations. This procedure is a standing human/AI workflow, not a claim
that a machine enforcement mechanism has been implemented.
