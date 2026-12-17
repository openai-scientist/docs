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
    s_signed_out --> s_awaiting_code: request code
    s_awaiting_code --> s_valid_code: submit code
    s_valid_code --> s_awaiting_code: [else]
    s_valid_code --> s_signed_in: [code valid]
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
    s_draft --> s_data_ready: add data
    s_data_ready --> s_draft: remove data
    s_data_ready --> s_researching: start run
    s_researching --> s_data_ready: runs end
    s_researching --> s_needs_review: await review
    s_needs_review --> s_researching: review done
    s_needs_review --> s_data_ready: runs end
    s_data_ready --> s_completed: complete
    s_completed --> s_data_ready: reopen [has data]
    s_draft --> s_completed: complete
    s_completed --> s_draft: reopen [no data]
```

## State-Machine-Diagrams.drawio / Data Management

```mermaid
stateDiagram-v2
    state s_choice <<choice>>
    state "pending" as s_pending
    state "approved" as s_approved
    state "rejected" as s_rejected
    [*] --> s_choice
    s_choice --> s_pending: [needs approval]
    s_choice --> s_approved: [else]
    s_pending --> s_approved: approve
    s_approved --> s_pending: add version
    s_pending --> s_rejected: reject
    s_rejected --> s_pending: add version
    s_approved --> s_rejected: reject
    s_rejected --> s_approved: approve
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
    [*] --> s_running: Researcher starts [readable data, BR-06]
    s_running --> s_abandoned: Researcher abandons [reason given, BR-10]
    s_running --> s_stopped: Researcher stops [reason given, BR-10]
    s_running --> s_failed: Researcher marks failed [reason given, BR-10]
    s_running --> s_completed: Researcher completes / freeze outputs
```

## State-Machine-Diagrams.drawio / Design Protocol

```mermaid
stateDiagram-v2
    state "draft" as s_draft
    state "proposed" as s_proposed
    state "rejected" as s_rejected
    state "committed" as s_committed
    [*] --> s_draft
    s_draft --> s_proposed: submit
    s_proposed --> s_rejected: return
    s_rejected --> s_proposed: resubmit
    s_proposed --> s_committed: approve
    s_committed --> s_proposed: submit deviation
```

## State-Machine-Diagrams.drawio / Link

```mermaid
stateDiagram-v2
    state "Submitted" as s_submitted
    state "Changes requested" as s_changes_requested
    state "Rejected" as s_rejected
    state "Approved" as s_approved
    state "Withdrawn" as s_withdrawn
    state "Accepted" as s_accepted
    state "Declined" as s_declined
    [*] --> s_submitted: Researcher requests
    s_submitted --> s_changes_requested: Manager requests changes [reason given, BR-07]
    s_submitted --> s_rejected: Manager rejects [reason given, BR-07]
    s_submitted --> s_approved: Manager approves [BR-07]
    s_changes_requested --> s_submitted: Researcher revises
    s_approved --> s_accepted: Researcher accepts / pin approved inputs
    s_approved --> s_declined: Researcher declines
    s_changes_requested --> s_withdrawn: Requester or Manager withdraws
    s_submitted --> s_withdrawn: Requester or Manager withdraws
    s_approved --> s_withdrawn: Requester or Manager withdraws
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
    s_pending --> s_sending: send [has message]
    s_pending --> s_skipped: send [no message]
    s_sending --> s_delivery: get result
    s_delivery --> s_sent: [sent]
    s_delivery --> s_failed: [out of retries]
    s_delivery --> s_pending: [else]
    s_pending --> s_skipped: preparation error
    s_sent --> [*]
    s_failed --> [*]
    s_skipped --> [*]
```

## State-Machine-Diagrams.drawio / Administration & Monitoring

```mermaid
stateDiagram-v2
    state "active" as s_active
    state "resolved" as s_resolved
    [*] --> s_active
    s_active --> s_active: acknowledge
    s_active --> s_resolved: errors recover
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
    [*] --> s_c
    s_c --> s_draft: [draft]
    s_c --> s_proposed: [proposed]
    s_c --> s_committed: [else]
    s_draft --> s_proposed: propose
    s_proposed --> s_approved: approve
    s_proposed --> s_rejected: reject
    s_off --> s_superseded: newer version official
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
    [*] --> s_submitted: Researcher requests
    s_submitted --> s_changes_requested: Manager requests changes [reason given, BR-07]
    s_submitted --> s_rejected: Manager rejects [reason given, BR-07]
    s_submitted --> s_approved: Manager approves [BR-07]
    s_changes_requested --> s_submitted: Researcher revises
    s_approved --> s_accepted: Researcher accepts / pin approved inputs
    s_approved --> s_declined: Researcher declines
    s_changes_requested --> s_withdrawn: Requester or Manager withdraws
    s_submitted --> s_withdrawn: Requester or Manager withdraws
    s_approved --> s_withdrawn: Requester or Manager withdraws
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
    [*] --> s_idle
    s_idle --> s_running: send turn
    s_running --> s_c: turn finishes
    s_c --> s_waiting: [awaiting approval]
    s_c --> s_idle: [else]
    s_waiting --> s_running: decide approvals
```

## State-Machine-Workspace.drawio / Protocol

```mermaid
stateDiagram-v2
    state "Draft" as s_draft
    state "Submitted for lock" as s_submitted
    state "Returned for revision" as s_returned
    state "Locked" as s_locked
    [*] --> s_draft: Researcher creates
    s_draft --> s_submitted: Researcher submits [checks complete, BR-16]
    s_submitted --> s_returned: Manager returns [reason given]
    s_returned --> s_draft: Researcher revises
    s_submitted --> s_locked: Manager approves [BR-16] / lock version
    s_locked --> s_draft: Researcher changes [BR-22] / record deviation
```
