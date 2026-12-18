# BeyondAI-Scientist sequence diagrams

Updated 2026-12-12. Scope: 8 grouped editable files with 71 tabs, the existing 5 Report 7 tabs, and the standalone Email Code page. File and tab counts and page IDs are preserved. Folder names remain stable for integration; three contradictory file names are changed below.

This inventory supersedes the previous Report 7 sequence inventory. The redraw follows the supplied Workspace diagram brief and UC map. No file outside `diagrams/08-sequence` is changed by this task. No commit or PNG export is included.

## State and sources

- Current state: account, Project, datasets and connections, Workspace Runs, Data and Question handoffs, Workspace Agent, Design, notifications, Skills, budgets, releases and administration. Backend names are checked against production Python source; the focused Workspace route implementations were read directly.
- Transition: Hand Off a Product by Link shows the receiving Researcher accepting or declining, as required by the brief. Current `respond_link` / `links.respond` instead authorizes the requester. This permission difference is deliberate and remains unimplemented.
- Target state: the three Execution system sequences describe UC-38 to UC-41 from the final direction. Their only participants are Researcher and BeyondAI-Scientist. They use user actions and system responses because the complete Workspace API does not exist; no backend function, endpoint, or class is invented for it.
- Repository lifelines remain a design responsibility boundary, as in the approved style. Current routers often use SQLAlchemy directly. Repository to Database messages are exclusively `query(criteria)` or `save(records)`; the diagram does not claim these repositories exist as backend classes.
- Displayed arguments are abbreviated for readability. Static validation proves function names occur in production source; it does not validate Python call signatures or execute requests.

Authoritative product docs, read in this task:

- [workspace-architecture-review.md](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/docs/workspace-architecture-review.md>)
- [workspace-handoff-contract.md](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/docs/workspace-handoff-contract.md>)
- [hypothesis-workspace-method.md](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/docs/hypothesis-workspace-method.md>)
- [frontend-handoff.md](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/docs/frontend-handoff.md>)

Primary source files:

- [workspace/runs_routes.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/runs_routes.py>)
- [workspace/runs.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/runs.py>)
- [workspace/router.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/router.py>)
- [workspace/turns.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/turns.py>)
- [workspace/links_routes.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/links_routes.py>)
- [workspace/links.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/links.py>)
- [workspace/design/routes.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/design/routes.py>)
- [workspace/design/run.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/design/run.py>)
- [workspace/design/critic.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/design/critic.py>)
- [workspace/design/review.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/design/review.py>)
- [workspace/design/intake.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/design/intake.py>)
- [workspace/design/assistant.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/design/assistant.py>)
- [workspace/data/lifecycle_routes.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/data/lifecycle_routes.py>)
- [workspace/question/routes.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/question/routes.py>)
- [workspace/question/agent.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/question/agent.py>)
- [workspace/skill_context.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/skill_context.py>)
- [identity/router/auth.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/identity/router/auth.py>)
- [projects/router/projects.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/projects/router/projects.py>)
- [datasets/router.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/datasets/router.py>)
- [notifications/router.py](</Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/notifications/router.py>)

## Report 7 pages and PNG destinations

All five pages keep IDs `report7-1` through `report7-5`. Existing Figure PNGs are stale until the controller exports them from the updated editable file.

| Figure | Tab | New interaction | PNG destination |
|---|---:|---|---|
| 26 | 1 | Start and Finish a Workspace Run | `report7/Figure-26.png` |
| 27 | 2 | Agent Question and Human Approval | `report7/Figure-27.png` |
| 28 | 3 | Hand Off a Product by Link | `report7/Figure-28.png` |
| 29 | 4 | Submit Design Critic Review and Protocol Lock | `report7/Figure-29.png` |
| 30 | 5 | Run a Design Dry Run | `report7/Figure-30.png` |

## File names changed

Group directories remain unchanged. Only the `.drawio` file names below changed; old PNGs remain untouched.

| Previous file | Replacement file |
|---|---|
| `04-research-run-orchestration/Sequence-Diagrams-Research-Run-Orchestration.drawio` | [Workspace-Runs](04-research-run-orchestration/Sequence-Diagrams-Workspace-Runs.drawio) |
| `05-research-engines/Sequence-Diagrams-Research-Engines.drawio` | [Workspace-Design-Execution](05-research-engines/Sequence-Diagrams-Workspace-Design-Execution.drawio) |
| `06-ai-principal-investigator/Sequence-Diagrams-AI-Principal-Investigator.drawio` | [Workspace-Agent](06-ai-principal-investigator/Sequence-Diagrams-Workspace-Agent.drawio) |

## Group tab inventory

Every row retains its original numeric page ID. The former slot is listed to make report remapping reviewable. PNG names in this folder still describe the previous content and are not validation evidence.

### Authentication & Account

[Authentication-Account](01-authentication-account/Sequence-Diagrams-Authentication-Account.drawio), 5 tabs.

| Tab | Previous slot | Current interaction | State / UC |
|---:|---|---|---|
| 1 | Sign In With Email Code | Sign In With Email Code | current-state; UC-01 |
| 2 | Sign In With Google | Sign In With Google | current-state; retained supported feature |
| 3 | Complete Onboarding and Update Profile | Complete Onboarding and Update Profile | current-state; retained supported feature |
| 4 | Sign Out | Sign Out | current-state; retained supported feature |
| 5 | View Unauthorized and Session Expired Pages | View Unauthorized and Session Expired Pages | current-state; retained supported feature |

### Project Workspace

[Project-Workspace](02-project-workspace/Sequence-Diagrams-Project-Workspace.drawio), 12 tabs.

| Tab | Previous slot | Current interaction | State / UC |
|---:|---|---|---|
| 1 | Create Project | Create Project | current-state; retained supported feature |
| 2 | View Project List and Overview | View Project List and Overview | current-state; retained supported feature |
| 3 | Update Archive or Complete Project | Update Archive or Complete Project | current-state; retained supported feature |
| 4 | Manage Members and Invitations | Manage Members and Invitations | current-state; retained supported feature |
| 5 | Manage Documents | Manage Documents | current-state; retained supported feature |
| 6 | Manage Project Integrations and Notification Preferences | Manage Project Integrations and Notification Preferences | current-state; retained supported feature |
| 7 | Accept or Decline Invitation | Accept or Decline Invitation | current-state; retained supported feature |
| 8 | Resend or Cancel Invitation | Resend or Cancel Invitation | current-state; retained supported feature |
| 9 | Transfer Ownership | Transfer Ownership | current-state; retained supported feature |
| 10 | Delete Project | Delete Project | current-state; retained supported feature |
| 11 | View Project Activity and Audit Log | View Project Activity and Audit Log | current-state; retained supported feature |
| 12 | Configure Project Settings and Monthly Budget | Configure Project Settings and Monthly Budget | current-state; retained supported feature |

### Data Management

[Data-Management](03-data-management/Sequence-Diagrams-Data-Management.drawio), 9 tabs.

| Tab | Previous slot | Current interaction | State / UC |
|---:|---|---|---|
| 1 | Upload Dataset | Upload Dataset | current-state; retained supported feature |
| 2 | View Dataset Detail | View Dataset Detail | current-state; retained supported feature |
| 3 | Manage Data Connection and Import | Manage Data Connection and Import | current-state; retained supported feature |
| 4 | Rename or Delete Dataset | Rename or Delete Dataset | current-state; retained supported feature |
| 5 | Upload New Dataset Version | Upload New Dataset Version | current-state; retained supported feature |
| 6 | Download or Preview Dataset Version | Download or Preview Dataset Version | current-state; retained supported feature |
| 7 | Browse and Preview Connection Source | Browse and Preview Connection Source | current-state; retained supported feature |
| 8 | Rename Test or Delete Data Connection | Rename Test or Delete Data Connection | current-state; retained supported feature |
| 9 | Connect Google Sheets and Drive | Connect Google Sheets and Drive | current-state; retained supported feature |

### Workspace Runs

[Workspace-Runs](04-research-run-orchestration/Sequence-Diagrams-Workspace-Runs.drawio), 17 tabs.

| Tab | Previous slot | Current interaction | State / UC |
|---:|---|---|---|
| 1 | Start Research Run | Start a Workspace Run | current-state; UC-24 |
| 2 | Monitor Run in Run Studio | Monitor Workspace Run and Study Record | current-state; UC-24; UC-25 |
| 3 | Answer Gate | Agent Question and Human Approval | current-state; UC-30 |
| 4 | Accept Send Back or Rerun Stage | Hand Off a Product by Link | transition; UC-32; UC-43; UC-48 |
| 5 | Cancel and Synchronize Run | Stop a Workspace Run | current-state; UC-27 |
| 6 | Raise Token Budget | Read Spending Ceiling and Ledger | current-state; UC-51 |
| 7 | View Review Rounds Diffs and Artifacts | Review an Experiment Design Step | current-state; UC-44 |
| 8 | Comment On Run | Create and Open a Workspace | current-state; UC-17 |
| 9 | View Run List | View Workspace Run History | current-state; UC-24; UC-25 |
| 10 | View Recovery State | Read Phase Progress and Blockers | current-state; UC-26; UC-33 |
| 11 | Download and Compare Artifacts | Download and Compare Artifacts | current-state; UC-47 |
| 12 | View Iteration Summary | View Workspace Product Lineage | current-state; UC-47 |
| 13 | Edit or Delete Comment | Revise or Withdraw a Link | current-state; UC-32 |
| 14 | Approve Additional Spending | Approve Additional Spending | current-state; UC-49; UC-50 |
| 15 | Review and Approve a Release Manifest | Review and Approve a Release Manifest | current-state; UC-52 |
| 16 | Export a Research Dossier | Share an Approved Release Manifest | current-state; UC-53 |
| 17 | Amend a Research Case | Finish a Workspace Run | current-state; UC-25 |

### Question Design and Execution Workspaces

[Workspace-Design-Execution](05-research-engines/Sequence-Diagrams-Workspace-Design-Execution.drawio), 9 tabs.

| Tab | Previous slot | Current interaction | State / UC |
|---:|---|---|---|
| 1 | Dataset Stage | Prepare Data and Publish a Handoff | current-state; UC-26; UC-28; UC-29; UC-31 |
| 2 | Hypothesis Stage | Develop Hypotheses and Hand the Question | current-state; UC-33; UC-34 |
| 3 | Experiment Design Stage | Create an Experiment Design | current-state; UC-36 |
| 4 | Execution Stage | Run Experiments from the Locked Protocol | target-state; UC-38 |
| 5 | Paper Stage | Read the Result and Its Claim Label | target-state; UC-39 |
| 6 | Independent Review and Revision Rounds | Submit Design Critic Review and Protocol Lock | current-state; UC-44; UC-46; UC-37 |
| 7 | Build Literature Base | Build Literature Base from Search | current-state; UC-35 |
| 8 | Lock an Analysis Plan and Request a Deviation | Run a Design Dry Run | current-state; UC-45 |
| 9 | Triage Exploration Candidates | Recompute Results and Open the Sealed Holdout Once | target-state; UC-40; UC-41 |

### Workspace Agent

[Workspace-Agent](06-ai-principal-investigator/Sequence-Diagrams-Workspace-Agent.drawio), 5 tabs.

| Tab | Previous slot | Current interaction | State / UC |
|---:|---|---|---|
| 1 | Charter and Directives | Open a Workspace Agent Session | current-state; UC-30 |
| 2 | Stage Outcome Failure and Close Consultations | Run a Design Dry Run | current-state; UC-45 |
| 3 | Endorse or Retry Consultation | Ask the Design Assistant | current-state; UC-42 |
| 4 | View Lab Notebook | Read the Study Record | current-state; UC-24; UC-47 |
| 5 | View PI Overview and Close Report | Pin or Upgrade a Workspace Skill | current-state; UC-57 |

### Notifications and Links

[Notifications-Integrations](07-notifications-integrations/Sequence-Diagrams-Notifications-Integrations.drawio), 5 tabs.

| Tab | Previous slot | Current interaction | State / UC |
|---:|---|---|---|
| 1 | Receive Notifications | Receive Notifications | current-state; UC-04 |
| 2 | View Reviewer Queue | Approve Return or Reject a Link | current-state; UC-48 |
| 3 | Set Notification Preferences | Set Notification Preferences | current-state; UC-04; UC-14 |
| 4 | Mark Notifications as Read | Mark Notifications as Read | current-state; UC-05 |
| 5 | View Decision Inbox | View Links and Pending Agent Questions | current-state; UC-30; UC-32; UC-43 |

### Administration & Monitoring

[Administration-Monitoring](08-administration-monitoring/Sequence-Diagrams-Administration-Monitoring.drawio), 9 tabs.

| Tab | Previous slot | Current interaction | State / UC |
|---:|---|---|---|
| 1 | Manage Users | Manage Users | current-state; retained supported feature |
| 2 | Configure Models and Decision Provider | Configure Models and Keys | current-state; retained supported feature |
| 3 | Edit Platform and Engine Settings | Pin or Upgrade a Workspace Skill | current-state; UC-57 |
| 4 | View Usage Audit Log and Log Monitoring | View Usage Audit Log and Log Monitoring | current-state; retained supported feature |
| 5 | View Admin Overview | View Admin Overview | current-state; retained supported feature |
| 6 | View and Edit User Detail | View and Edit User Detail | current-state; retained supported feature |
| 7 | View All Projects | View All Projects | current-state; retained supported feature |
| 8 | Grant or Revoke Tenant Admin | Grant or Revoke Tenant Admin | current-state; retained supported feature |
| 9 | View System Health and Acknowledge Alerts | View System Health and Acknowledge Alerts | current-state; retained supported feature |

## Style and lifecycle details

- The existing builder layout is retained: white background, black 1 px strokes, Arial 12, actor figures, rectangular headers, dashed lifelines, activation bars, filled synchronous calls, open asynchronous arrows, dashed open replies, numbered messages and combined fragments. No outer frame is added, following this folder's approved exception. There are no canvas notes.
- Start records exact input versions, environment and lineage and refuses a second open Run. Finish refuses a running or waiting agent turn and freezes outputs and metrics. Non-completed endings require a reason. Handoff completion follows the Workspace-specific publication gate; a new Run is required for later work.
- Link records the submitted product versions and hashes, a version-bound PM decision, acceptance or decline, and target pins. Data to Question acceptance starts a new target Run. Question to Design acceptance receives the snapshot without automatically starting a Design Run. Revision and withdrawal have their own existing tab.
- Design advisory review runs Methodologist then Skeptic. Independent S9 Critic reads only the Protocol, keeps Skill and model provenance, and records a plan hash. Submission reports blockers and stores the full proposed Protocol. PM lock creates a committed version with approved_version and lock_hash, subject to separation of approval and sealed-row constraints.
- Dry run returns a job ID before completion. Its background job uses development data with a shuffled outcome in the sandbox, retains the sealed holdout, and records the result, plan hash, data/code/environment provenance and leakage checks. Results are read after job acceptance.

## Known implementation gaps and verification limits

1. Link response actor differs as described above. The canvas follows the brief; code is read-only.
2. Design lock is currently a direct per-design workflow. It is not formally tied to finishing a Workspace Run, and the registry does not publish a Design-to-Execution Link product. The redraw does not depict that integration as working.
3. Execution experiment expansion, manifest-identified Runs, independent recomputation, reproducibility, Result labels and one-time post-lock holdout opening are target behaviour. Existing low-level/legacy utilities are not evidence that the complete Workspace flow is implemented.
4. A Critic without an independent model can currently return an explicit independence limitation. The diagrams retain the independence result rather than claiming every review used another model. Runtime request handling and concurrency/restart recovery are not exercised by this documentation task.
5. The retained Release Manifest and sharing endpoints still build packages from legacy run records. Their code-backed flow remains valid for that endpoint; integration with new Workspace products is not asserted.
6. No PNG was exported and no rendered-image or A4/Word check was performed. Existing PNGs are stale. Bounds and connector checks below are structural checks, not a claim of visual render approval.

## Rebuild and validation

```sh
python3 diagrams/08-sequence/build_sequence_groups.py
python3 diagrams/08-sequence/build_sequence_groups.py report7
python3 diagrams/08-sequence/build_sign_in_with_email_code.py
python3 diagrams/08-sequence/validate_sequence_groups.py
```

Validation completed on 2026-12-12:

- All three builders completed without errors and without PNG output.
- `xmllint --noout` passed on all 10 changed `.drawio` files.
- The validator passed for 71 group tabs, 5 Report 7 tabs and the standalone page: deterministic source/model equality, stable page counts, complete numbering, reference integrity, lifeline names, page bounds, horizontal messages, and Repository/Database boundaries.
- 229 distinct backend function names were located in production source. ORM and external connector boundary methods have an explicit allowlist.
- `git diff --check -- diagrams/08-sequence` passed. Local Markdown links were checked; no link targets a removed editable file.

## Changes in this redraw

2026-12-12: replaced old orchestration, engine and AI PI sequence content with Workspace Runs, product Links, agent approvals and Design workflows; retained and checked supported account/Project/data/admin flows; preserved 10 editable files and 77 pages; updated the 5 report-page mappings and 3 file names. Sources and validation are listed above. Root requirements, report files, other diagram folders and the root changelog are outside the assigned scope; no commit is performed.
