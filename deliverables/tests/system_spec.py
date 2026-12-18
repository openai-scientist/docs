"""System test sheets of the Workspace edition: one sheet per feature group, one test case per API test.

Every test function of the listed files under services/management/tests/integration becomes one TC. The test
drives the real FastAPI application through HTTP with a fresh database, so each TC is an end-to-end check of a
use case through the API. Each file names the use cases (Chapter III) it verifies; that gives the TC-UC map.
"""

MODULES = [
    ('Account and Access', 'Users sign in with an emailed code or Google, keep a session, sign out, edit their profile and delete their account.', [
        ('identity/test_email_sign_in', ['UC-01']),
        ('identity/test_auth_and_health', ['UC-01', 'UC-02']),
        ('identity/test_user_profile_api', ['UC-03']),
        ('identity/test_avatar_api', ['UC-03']),
        ('identity/test_account_delete', ['UC-03']),
    ]),
    ('Notifications', 'Members read notifications, mark them read and keep their notification preferences.', [
        ('notifications/test_comments_and_notifications_api', ['UC-04', 'UC-05']),
        ('notifications/test_notification_preferences', ['UC-04']),
        ('notifications/test_notification_stream', ['UC-04']),
        ('notifications/test_search', ['UC-04']),
    ]),
    ('Project Management', 'A Project Manager creates and manages a project, its members, settings, documents, activity and ownership.', [
        ('projects/test_projects_api', ['UC-06', 'UC-07', 'UC-08', 'UC-09', 'UC-10']),
        ('projects/test_transfer_and_delete', ['UC-11']),
        ('projects/test_project_invitations', ['UC-12', 'UC-13']),
        ('projects/test_project_settings_api', ['UC-14']),
        ('projects/test_activity_api', ['UC-15']),
        ('projects/test_project_files_api', ['UC-16']),
    ]),
    ('Research Data', 'Members upload datasets as versions, view, rename and delete them, and import from data connections.', [
        ('datasets/test_datasets_api', ['UC-18', 'UC-19', 'UC-20', 'UC-21']),
        ('connections/test_connections_api', ['UC-22']),
        ('connections/test_connection_browse_api', ['UC-22']),
        ('datasets/test_dataset_imports_api', ['UC-23']),
    ]),
    ('Workspaces and Runs', 'A Researcher opens a Workspace, starts and finishes its Runs, answers the agent and links Workspaces.', [
        ('workspace/test_dataset_lifecycle', ['UC-17']),
        ('workspace/test_workspace_runs', ['UC-24', 'UC-25', 'UC-27']),
        ('workspace/test_workspace_hitl', ['UC-30']),
        ('workspace/test_workspace_decision_rights', ['UC-30']),
        ('workspace/test_workspace_links', ['UC-32', 'UC-43', 'UC-48']),
    ]),
    ('Data Workspace', 'The Data Workspace profiles and diagnoses a dataset, applies approved cleaning, seals the holdout and publishes the handoff.', [
        ('workspace/test_workspace_data', ['UC-26', 'UC-28', 'UC-29']),
        ('workspace/test_workspace_eda', ['UC-26', 'UC-31']),
        ('workspace/test_workspace_integrity', ['UC-29', 'UC-42']),
        ('workspace/test_workspace_critic', ['UC-28']),
    ]),
    ('Question Workspace', 'The Question Workspace frames the question, develops hypotheses and reads the literature base.', [
        ('workspace/test_workspace_question', ['UC-33', 'UC-34']),
        ('workspace/test_workspace_knowledge', ['UC-35']),
    ]),
    ('Design Workspace', 'The Design Workspace builds an experiment design, reviews its steps, runs a dry run and locks the Protocol.', [
        ('workspace/test_workspace_design', ['UC-36', 'UC-37', 'UC-38', 'UC-44', 'UC-45', 'UC-46']),
    ]),
    ('Execution Workspace', 'The Execution Workspace runs the locked Protocol, reports the Result and assembles the research package.', [
        ('workspace/test_execution_workspace', ['UC-39', 'UC-40', 'UC-41', 'UC-42']),
        ('workspace/test_workspace_deliverables', ['UC-47']),
    ]),
    ('Budget and Spending', 'Spending is charged to the project budget, warned on and stopped at the ceiling.', [
        ('projects/test_spending_usage', ['UC-51']),
        ('workspace/test_workspace_spending', ['UC-49', 'UC-50']),
    ]),
    ('Release', 'A release manifest is reviewed, approved and shared.', [
        ('research/test_releases', ['UC-52', 'UC-53']),
    ]),
    ('Administration and Monitoring', 'The Platform Admin manages users, model keys and Skills, reads the audit log, service health and operating metrics.', [
        ('monitoring/test_admin_log_monitoring_api', ['UC-56']),
        ('monitoring/test_admin_overview_api', ['UC-54', 'UC-56']),
        ('monitoring/test_admin_usage_api', ['UC-56']),
        ('audit/test_audit_chain', ['UC-56']),
        ('workspace/test_skill_registry', ['UC-57']),
        ('research/test_admin_models_api', ['UC-55']),
        ('identity/test_tenants', ['UC-55']),
    ]),
]
