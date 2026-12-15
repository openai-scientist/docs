# State Machine Diagrams - current Workspace lifecycles

Generated from both editable files. Draw.io remains the geometry source.

Scope and code gaps: [design inventory](State-Machine-Diagrams-design.md).

## State-Machine-Diagrams.drawio / Authentication & Account

```mermaid
stateDiagram-v2
    state "Signed out" as s_signed_out
    state "Awaiting email code" as s_awaiting_code
    state s_valid_code <<choice>>
    state "Signed in" as s_signed_in
    [*] --> s_signed_out
    s_signed_out --> s_awaiting_code: code requested
    s_awaiting_code --> s_valid_code: code submitted
    s_valid_code --> s_awaiting_code: [else]
    s_valid_code --> s_signed_in: [code valid and usable]
    s_signed_in --> [*]
```

## State-Machine-Diagrams.drawio / Project Workspace

```mermaid
stateDiagram-v2
    state "draft" as s_draft
    state "data_ready" as s_data_ready
    state "researching" as s_researching
    state "needs_review" as s_needs_review
    state "completed" as s_completed
    [*] --> s_draft
    s_draft --> s_data_ready: refresh_project_status [has_data; no active run]
    s_data_ready --> s_draft: refresh_project_status [no data; no active run]
    s_data_ready --> s_researching: refresh_project_status [active run; not awaiting_review]
    s_researching --> s_data_ready: refresh_project_status [no active run; has_data]
    s_researching --> s_needs_review: refresh_project_status [awaiting_review]
    s_needs_review --> s_researching: refresh_project_status [active; not awaiting_review]
    s_needs_review --> s_data_ready: refresh_project_status [no active run; has_data]
    s_data_ready --> s_completed: complete_project [no active run]
    s_completed --> s_data_ready: reopen_project [has_data; no active run]
    s_draft --> s_completed: complete_project [no active run]
    s_completed --> s_draft: reopen_project [no data; no active run]
```

## State-Machine-Diagrams.drawio / Data Management

```mermaid
stateDiagram-v2
    state s_choice <<choice>>
    state "pending" as s_pending
    state "approved" as s_approved
    state "rejected" as s_rejected
    [*] --> s_choice: / settle_new_dataset
    s_choice --> s_pending: [approval_required and not is_active_manager]
    s_choice --> s_approved: [else]
    s_pending --> s_approved: decide_dataset_approval [decision = approve]
    s_approved --> s_pending: settle_new_version [approval_required; not manager]
    s_pending --> s_rejected: decide_dataset_approval [decision = reject]
    s_rejected --> s_pending: settle_new_version [approval_required; not manager]
    s_approved --> s_rejected: decide_dataset_approval [decision = reject]
    s_rejected --> s_approved: decide_dataset_approval [decision = approve]
```

## State-Machine-Diagrams.drawio / Workspace Run

```mermaid
stateDiagram-v2
    state "Running" as s_running
    state "Abandoned" as s_abandoned
    state "Stopped" as s_stopped
    state "Failed" as s_failed
    state "Completed" as s_completed
    s_abandoned --> [*]
    s_stopped --> [*]
    s_failed --> [*]
    s_completed --> [*]
    [*] --> s_running: / start a Run
    s_running --> s_abandoned: finish [abandoned, with reason] / freeze outputs
    s_running --> s_stopped: finish [stopped, with reason] / freeze outputs
    s_running --> s_failed: finish [failed, with reason] / freeze outputs
    s_running --> s_completed: finish [completed] / freeze outputs
```

## State-Machine-Diagrams.drawio / Design Protocol

```mermaid
stateDiagram-v2
    state "draft" as s_draft
    state "proposed" as s_proposed
    state "rejected" as s_rejected
    state "committed" as s_committed
    [*] --> s_draft: / create_design
    s_draft --> s_proposed: submit_design [no blockers] / create proposed version
    s_proposed --> s_rejected: return_design / record reason
    s_rejected --> s_proposed: submit_design [no blockers] / create new version
    s_proposed --> s_committed: approve_design [lock allowed] / approve; commit locked version
    s_committed --> s_proposed: submit_design [deviation; no blockers] / create proposed version
```

## State-Machine-Diagrams.drawio / Link

```mermaid
stateDiagram-v2
    state "submitted" as s_submitted
    state "changes_requested" as s_changes_requested
    state "rejected" as s_rejected
    state "approved" as s_approved
    state "withdrawn" as s_withdrawn
    state "accepted" as s_accepted
    state "declined" as s_declined
    [*] --> s_submitted: / request_link
    s_submitted --> s_changes_requested: decide [decision = request_changes] / record reason
    s_submitted --> s_rejected: decide [decision = reject] / record reason
    s_submitted --> s_approved: decide [decision = approve] / record approved version
    s_changes_requested --> s_submitted: revise / new submission
    s_approved --> s_accepted: respond [accept] / pin approved inputs
    s_approved --> s_declined: respond [not accept] / start nothing
    s_changes_requested --> s_withdrawn: withdraw [requester or manager]
    s_submitted --> s_withdrawn: withdraw [requester or manager]
    s_approved --> s_withdrawn: withdraw [requester or manager]
    s_withdrawn --> [*]
    s_rejected --> [*]
    s_accepted --> [*]
    s_declined --> [*]
```

## State-Machine-Diagrams.drawio / Notifications & Integrations

```mermaid
stateDiagram-v2
    state "pending" as s_pending
    state "sending" as s_sending
    state "sent" as s_sent
    state "failed" as s_failed
    state "skipped" as s_skipped
    state s_delivery <<choice>>
    [*] --> s_pending
    s_pending --> s_sending: _send_one [message != None] / attempts += 1
    s_pending --> s_skipped: _send_one [message = None]
    s_sending --> s_delivery: send / receive result
    s_delivery --> s_sent: [sent]
    s_delivery --> s_failed: [not sent; attempts >= MAX_ATTEMPTS]
    s_delivery --> s_pending: [else] / retry
    s_pending --> s_skipped: send_pending [preparation error]
    s_sent --> [*]
    s_failed --> [*]
    s_skipped --> [*]
```

## State-Machine-Diagrams.drawio / Administration & Monitoring

```mermaid
stateDiagram-v2
    state "active" as s_active
    state "resolved" as s_resolved
    [*] --> s_active: / create alert
    s_active --> s_active: acknowledge_monitoring_alert / record acknowledged_at
    s_active --> s_resolved: evaluate [error_rate <= recovery] / set resolved_at; clear active_key
    s_resolved --> [*]
```

## State-Machine-Workspace.drawio / Workspace Object

```mermaid
stateDiagram-v2
    state s_c <<choice>>
    state "draft" as s_draft
    state "proposed" as s_proposed
    state "rejected" as s_rejected
    state "Official" as s_off {
        state "approved" as s_approved
        state "committed" as s_committed
    }
    state "superseded" as s_superseded
    [*] --> s_c: / create_object
    s_c --> s_draft: [status = draft]
    s_c --> s_proposed: [status = proposed]
    s_c --> s_committed: [else]
    s_draft --> s_proposed: transition [to = proposed]
    s_proposed --> s_approved: transition [to = approved]
    s_proposed --> s_rejected: transition [to = rejected]
    s_off --> s_superseded: _became_official [newer version]
    s_rejected --> [*]
    s_superseded --> [*]
```

## State-Machine-Workspace.drawio / Link

```mermaid
stateDiagram-v2
    state "Submitted" as s_submitted
    state "Changes requested" as s_changes_requested
    state "Rejected" as s_rejected
    state "Approved" as s_approved
    state "Withdrawn" as s_withdrawn
    state "Accepted" as s_accepted
    state "Declined" as s_declined
    [*] --> s_submitted: / request a Link
    s_submitted --> s_changes_requested: decide [request changes] / record reason
    s_submitted --> s_rejected: decide [reject] / record reason
    s_submitted --> s_approved: decide [approve] / record approved version
    s_changes_requested --> s_submitted: revise / new submission
    s_approved --> s_accepted: respond [accept] / pin approved inputs
    s_approved --> s_declined: respond [decline] / start nothing
    s_changes_requested --> s_withdrawn: withdraw [requester or manager]
    s_submitted --> s_withdrawn: withdraw [requester or manager]
    s_approved --> s_withdrawn: withdraw [requester or manager]
    s_withdrawn --> [*]
    s_rejected --> [*]
    s_accepted --> [*]
    s_declined --> [*]
```

## State-Machine-Workspace.drawio / Agent Session

```mermaid
stateDiagram-v2
    state "idle" as s_idle
    state "running" as s_running
    state s_c <<choice>>
    state "waiting_approval" as s_waiting
    [*] --> s_idle: / open_session
    s_idle --> s_running: send_turn
    s_running --> s_c: turn_finished / settle session
    s_c --> s_waiting: [run_state != None]
    s_c --> s_idle: [else]
    s_waiting --> s_running: decide_approvals
```

## State-Machine-Workspace.drawio / Protocol

```mermaid
stateDiagram-v2
    state "Draft" as s_draft
    state "Submitted for lock" as s_submitted
    state "Returned for revision" as s_returned
    state "Locked" as s_locked
    [*] --> s_draft: / create from accepted inputs
    s_draft --> s_submitted: submit [checks complete, findings resolved] / create a new submitted version
    s_submitted --> s_returned: return [reason given]
    s_returned --> s_draft: revise
    s_submitted --> s_locked: approve [inputs current, holdout still sealed] / lock at version and hash
    s_locked --> s_draft: change after lock / record a deviation
```
