# Sign In With Email Code

[Editable](Sequence-Diagram-Sign-In-With-Email-Code.drawio) · [Builder](build_sign_in_with_email_code.py) · [Shared flow data](sequence_flows.py) · [Rules](rule.md) · [Validation and inventory](Sequence-Groups-design.md)

Updated 2026-12-12 against `management/identity/router/auth.py`, its sign-in code helpers and session helpers. The standalone page and Authentication tab 1 use the same flow data. The established white/black Arial sequence style, actor, lifelines, activation bars and `alt`/`opt` grammar remain in place; no outer frame is added.

At the request step, `start_email_sign_in` finds the user and may create an active account if signup is allowed. An active account can receive a newly issued code and link token. A suspended account, an address that cannot sign up, or a request within the resend cooldown receives the same public `VerificationPending` response without a new email. The email message is asynchronous; the pending response does not prove inbox delivery.

At verification, missing or suspended users and invalid or expired codes receive an error. A valid one-time challenge starts the session and verifies the email when necessary. Account creation belongs to the initial request, not to successful code verification. No actual code or token is embedded in the diagram.

The backend message names are snake_case functions checked against code. `Account Repository` is the requested design boundary between account operations and Database; it is not a claim that this class exists in the backend. Database messages are `query(criteria)` and `save(records)`.

The current redraw has been rebuilt and passed XML and structural validation. The existing [PNG](Sequence-Diagram-Sign-In-With-Email-Code.png) is stale; the controller will export it. No PNG export, rendered-image approval, runtime test or Word/A4 check is claimed here.
