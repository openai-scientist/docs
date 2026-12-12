57 UC slots and 9 group headings are preserved. “Keep” retains the exact heading. Execution use cases describe target behaviour, not completed implementation.

| Block id | Old heading | New heading | Keep or replace | Short reason with source |
|---|---|---|---|---|
| p435 | **4.2.1 Account, Profile and Notifications** | **4.2.1 Account, Profile and Notifications** | Keep | Retain supported account and notification functions. [Account], [Notifications]. |
| p437 | UC-01 Sign in (account created at first sign-in) | UC-01 Sign in (account created at first sign-in) | Keep | Retain sign-in and account creation for a new email address. [Account]. |
| p439 | UC-02 Sign out | UC-02 Sign out | Keep | Retain session sign-out. [Account]. |
| p441 | UC-03 Update profile | UC-03 Update profile | Keep | Retain profile updates. [Account]. |
| p443 | UC-04 View notifications | UC-04 View notifications | Keep | Retain notification listing and unread counts. [Notifications]. |
| p445 | UC-05 Mark notification as read | UC-05 Mark notification as read | Keep | Retain notification read status. [Notifications]. |
| p447 | **4.2.2 Project Workspace and Members** | **4.2.2 Projects, Members and Workspaces** | Replace | Distinguish Projects from their module Workspaces. [Workspace model]. |
| p449 | UC-06 Create Project | UC-06 Create Project | Keep | Retain Project creation. [Projects]. |
| p451 | UC-07 View Project | UC-07 View Project | Keep | Retain Project listing and details. [Projects]. |
| p453 | UC-08 Update Project | UC-08 Update Project | Keep | Retain Project updates. [Projects]. |
| p455 | UC-09 Archive Project | UC-09 Archive Project | Keep | Retain Project archival. [Projects]. |
| p457 | UC-10 Complete Project | UC-10 Complete Project | Keep | Retain Project completion. [Projects]. |
| p459 | UC-11 Delete Project (owner) | UC-11 Delete Project (owner) | Keep | Retain owner-controlled Project deletion. [Projects]. |
| p461 | UC-12 Manage members | UC-12 Manage members | Keep | Retain Project membership management. [Projects]. |
| p463 | UC-13 Accept or decline an invitation | UC-13 Accept or decline an invitation | Keep | Retain invitation responses. [Invitations]. |
| p465 | UC-14 Configure project settings | UC-14 Configure project settings | Keep | Retain Project settings. [Settings]. |
| p467 | UC-15 View project activity log | UC-15 View project activity log | Keep | Retain the Project activity view. [Activity]. |
| p469 | UC-16 Manage project documents | UC-16 Manage project documents | Keep | Retain document upload, listing and download. [Documents]. |
| p471 | UC-17 Comment on an object | UC-17 Create and open a Workspace | Replace | Replace comments tied to old research runs with Workspace creation and opening selected data. [Comments], [Workspaces], [Data lifecycle]. |
| p473 | **4.2.3 Research Data** | **4.2.3 Research Data** | Keep | Retain dataset and connection management alongside Data Workspace preparation. [Datasets], [Connections]. |
| p475 | UC-18 Upload a dataset | UC-18 Upload a dataset | Keep | Retain dataset upload; selected or uploaded data becomes Workspace input. [Datasets], [Workspace model]. |
| p477 | UC-19 View Dataset and Versions | UC-19 View Dataset and Versions | Keep | Retain dataset details and version listing. [Datasets]. |
| p479 | UC-20 Rename Dataset | UC-20 Rename Dataset | Keep | Retain dataset renaming. [Datasets]. |
| p481 | UC-21 Delete Dataset | UC-21 Delete Dataset | Keep | Retain dataset deletion with reference checks. [Datasets]. |
| p483 | UC-22 Manage Data Connections | UC-22 Manage Data Connections | Keep | Retain connection configuration, testing and inspection. [Connections]. |
| p485 | UC-23 Import from a data connection | UC-23 Import from a data connection | Keep | Retain connected-data import. [Connections], [Datasets]. |
| p487 | **4.2.4 Research Cases, Runs and Decisions** | **4.2.4 Workspace Runs, Data Preparation and Requests** | Replace | Replace research-case orchestration with Workspace sessions, data preparation and explicit requests. [Workspace model], [Data phases]. |
| p489 | UC-24 Start a run from a research case | UC-24 Start a Workspace Run | Replace | Start a working session with recorded inputs and versions. [Runs]. |
| p491 | UC-25 Amend a research case | UC-25 Finish a Workspace Run | Replace | Finish the session and freeze its outputs, metrics and ending status. [Runs]. |
| p493 | UC-26 Monitor and recover a run | UC-26 Understand and profile data | Replace | Cover observation units, column roles, dictionaries and data profiles. [Data phases]. |
| p495 | UC-27 Stop a run | UC-27 Stop a run | Keep | Retain stopping a Run; Workspace Runs record the stopped state and reason. [Run lifecycle]. |
| p497 | UC-28 Choose the next step | UC-28 Diagnose data and approve cleaning | Replace | Classify findings, preview changes and obtain approval before applying cleaning steps. [Data phases], [Data lifecycle]. |
| p499 | UC-29 Set preset and presence | UC-29 Seal the holdout | Replace | Record the holdout decision before inspection and preserve the exposure history. [Data actions], [Final direction]. |
| p501 | UC-30 Answer a decision inbox item | UC-30 Answer an agent question or approve a proposed change | Replace | Respond to Workspace agent questions and approve or reject proposed changes. [Approvals]. |
| p503 | UC-31 Confirm or overturn a tentative decision | UC-31 Publish the data handoff | Replace | Publish a versioned data handoff with provenance, constraints, readiness and limitations. [Data lifecycle], [Handoff contract]. |
| p505 | UC-32 Review AI PI advice | UC-32 Request a Link | Replace | Request transfer of a specific published product; allow revision or withdrawal. [Links]. |
| p507 | **4.2.5 Research Stages** | **4.2.5 Question, Design and Execution Workspaces** | Replace | Describe independent Workspace activities rather than automated research stages. [Architecture], [Final direction]. |
| p509 | UC-33 Run the dataset stage | UC-33 Frame the question and maintain the Research Canvas | Replace | Record purpose, scope, evidence, candidate questions and the selected question in the Canvas. [Question actions], [Question method]. |
| p511 | UC-34 Run the hypothesis stage | UC-34 Develop hypotheses and hand the question | Replace | Develop hypotheses when appropriate, complete critique and publish the question handoff. [Question actions], [Question completion]. |
| p513 | UC-35 Build Literature Base from Search | UC-35 Build Literature Base from Search | Keep | Retain literature search, screening, source cards and search records in the Question Workspace. [Literature]. |
| p515 | UC-36 Run the experiment design stage | UC-36 Create an experiment design and work through its steps | Replace | Create a design from an accepted Link and work through steps S1 to S9. [Design intake], [Architecture]. |
| p517 | UC-37 Lock a plan | UC-37 Lock the Protocol | Replace | Let the Project Manager lock the submitted Protocol at its approved version and hash. [Protocol lock]. |
| p519 | UC-38 Run the execution stage | UC-38 Run experiments from the locked Protocol | Replace | Target: expand experiments into recorded Runs with manifests, predictions, metrics and logs. [Final direction]. |
| p521 | UC-39 Read verdict, grade and claim ceiling | UC-39 Read the Result and its claim label | Replace | Target: read comparisons, uncertainty, deviations and the exploratory or confirmatory label. [Final direction]. |
| p523 | UC-40 Triage exploration candidates | UC-40 Recompute results and check reproducibility | Replace | Target: independently recompute metrics and rerun from the manifest to check predictions and identity. [Final direction]. |
| p525 | UC-41 Prepare a manuscript (optional) | UC-41 Open the sealed holdout once | Replace | Target: open the holdout once after Protocol lock and permanently record the exposure. [Final direction]. |
| p527 | UC-42 Decide on manuscript submission | UC-42 Ask the Design Assistant | Replace | Ask for design guidance, explanations and proposed changes within the current design session. [Design Assistant], [Architecture]. |
| p529 | **4.2.6 Artifact Acceptance and Review** | **4.2.6 Links, Design Review and Artifacts** | Replace | Cover explicit handoff decisions, design review, dry runs and artifact access. [Links], [Architecture]. |
| p531 | UC-43 Accept a hand-off object | UC-43 Accept or decline a Link | Replace | Pin approved versions in the receiving Workspace. Code currently assigns this response to the requester; the brief specifies the receiver. [Link response]. |
| p533 | UC-44 Review stage output | UC-44 Review an experiment design step | Replace | Request Methodologist and Skeptic review; include the independent Critic review at S9. [Design review], [Architecture]. |
| p535 | UC-45 Run the review loop | UC-45 Run a design dry run | Replace | Test the design in the sandbox without exposing the sealed holdout. [Dry run], [Architecture]. |
| p537 | UC-46 Invoke a persona on an object | UC-46 Submit an experiment design | Replace | Submit the current Protocol for Project Manager review after resolving blocking problems. [Design submission]. |
| p539 | UC-47 Download or compare artifacts | UC-47 Download or compare artifacts | Keep | Retain comparison and export through design and data revision artifacts. [Design comparison], [Design export], [Data comparison]. |
| p541 | UC-48 View reviewer queue | UC-48 Approve, return or reject a Link | Replace | Let the Project Manager approve a versioned request, request changes or reject it with reasons. [Link decision]. |
| p543 | **4.2.7 Budgets and Spending** | **4.2.7 Budgets and Spending** | Keep | Retain Project budget and spending controls. [Spending], [Credits]. |
| p545 | UC-49 Warn on and enforce budgets | UC-49 Warn on and enforce budgets | Keep | Retain warning thresholds and configured budget enforcement. [Spending]. |
| p547 | UC-50 Decide extra spend | UC-50 Decide extra spend | Keep | Retain approval-controlled additional credit allocation. [Credits]. |
| p549 | UC-51 Set the spending ceiling and read the ledger | UC-51 Set the spending ceiling and read the ledger | Keep | Retain spending settings and usage records. [Settings], [Spending], [Credits]. |
| p551 | **4.2.8 Release and Sharing** | **4.2.8 Release and Sharing** | Keep | Retain release approval and sharing; current implementation remains tied to run packages. [Releases]. |
| p553 | UC-52 Review and approve a Release Manifest | UC-52 Review and approve a Release Manifest | Keep | Retain manifest approval bound to selected assets and package hashes. [Releases]. |
| p555 | UC-53 Share an approved Release Manifest | UC-53 Share an approved Release Manifest | Keep | Retain sharing restricted to an approved manifest. [Release sharing]. |
| p557 | **4.2.9 Platform Administration** | **4.2.9 Platform Administration and Skills** | Replace | Retain administration and add Workspace Skill version management. [Users], [Monitoring], [Skills]. |
| p559 | UC-54 View project metadata | UC-54 View project metadata | Keep | Retain Project metadata access subject to existing permissions. [Projects], [Monitoring]. |
| p561 | UC-55 Manage Users and Keys | UC-55 Manage Users and Keys | Keep | Retain user administration and model credential management. [Users], [Keys]. |
| p563 | UC-56 Review audit log, health and operating metrics | UC-56 Review audit log, health and operating metrics | Keep | Retain audit inspection, health and operating metrics. [Audit], [Monitoring]. |
| p565 | UC-57 Run reviewer benchmarks | UC-57 Pin or upgrade a Skill | Replace | Pin Skill versions per Workspace and explicitly accept offered upgrades. [Skills], [Skill pinning]. |

**Removed old UCs**

The following old definitions are replaced in their existing slots:

- UC-17 Comment on an object
- UC-24 Start a run from a research case
- UC-25 Amend a research case
- UC-26 Monitor and recover a run
- UC-28 Choose the next step
- UC-29 Set preset and presence
- UC-30 Answer a decision inbox item
- UC-31 Confirm or overturn a tentative decision
- UC-32 Review AI PI advice
- UC-33 Run the dataset stage
- UC-34 Run the hypothesis stage
- UC-36 Run the experiment design stage
- UC-37 Lock a plan
- UC-38 Run the execution stage
- UC-39 Read verdict, grade and claim ceiling
- UC-40 Triage exploration candidates
- UC-41 Prepare a manuscript (optional)
- UC-42 Decide on manuscript submission
- UC-43 Accept a hand-off object
- UC-44 Review stage output
- UC-45 Run the review loop
- UC-46 Invoke a persona on an object
- UC-48 View reviewer queue
- UC-57 Run reviewer benchmarks

[Account]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/identity/router/auth.py:169>
[Notifications]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/notifications/router.py:173>
[Projects]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/projects/router/projects.py:91>
[Invitations]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/projects/router/invitations.py:106>
[Settings]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/projects/router/settings.py:47>
[Activity]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/projects/router/activity.py:56>
[Documents]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/projects/router/project_files.py:180>
[Comments]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/projects/router/comments.py:102>
[Workspaces]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/router.py:276>
[Workspace model]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/docs/frontend-handoff.md:54>
[Datasets]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/datasets/router.py:182>
[Connections]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/connections/router/connections.py:93>
[Runs]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/runs_routes.py:121>
[Run lifecycle]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/runs.py:55>
[Data phases]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/stages/dataset/src/logos_dataset/phases.py:24>
[Data lifecycle]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/data/lifecycle_routes.py:324>
[Data actions]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/data/routes.py:225>
[Approvals]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/router.py:561>
[Links]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/links.py:1>
[Link response]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/links_routes.py:243>
[Link decision]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/links.py:372>
[Handoff contract]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/docs/workspace-handoff-contract.md>
[Architecture]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/docs/workspace-architecture-review.md>
[Question actions]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/question/routes.py:338>
[Question method]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/docs/hypothesis-workspace-method.md>
[Question completion]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/question/routes.py:719>
[Literature]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/question/agent.py:339>
[Design intake]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/design/routes.py:612>
[Protocol lock]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/design/routes.py:1280>
[Design Assistant]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/design/routes.py:536>
[Design review]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/design/routes.py:1707>
[Dry run]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/design/routes.py:1576>
[Design submission]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/design/routes.py:1215>
[Design comparison]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/design/routes.py:1421>
[Design export]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/design/routes.py:1994>
[Data comparison]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/data/lifecycle_routes.py:1072>
[Spending]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/projects/spending_service.py:39>
[Credits]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/research/router/credits.py:131>
[Releases]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/research/router/releases.py:143>
[Release sharing]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/research/router/releases.py:246>
[Users]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/identity/router/users.py:85>
[Keys]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/research/router/admin_models.py:247>
[Audit]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/audit/router.py:22>
[Monitoring]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/monitoring/router/admin_overview.py:129>
[Skills]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/router.py:426>
[Skill pinning]: </Users/ngothanhdat/Documents/CODE/3. capstone/capstone-projects/projects/logos/services/management/src/management/workspace/skill_context.py:100>
[Final direction]: </private/tmp/claude-501/-Users-ngothanhdat-Documents-CODE-3--capstone-capstone-project-docs/85d274d2-1b04-4aa1-8839-f850f91903b9/scratchpad/r7/logos-final.txt>

