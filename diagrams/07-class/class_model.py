"""Class model for IV.3 (8 feature groups).

Three Workspace groups are current-code snapshots in workspace_class_model.py.
Five retained groups are legacy design proposals, not implementation claims.

Rows are read top to bottom: controller, services (and classes owned by another group,
shown by name only as `ref`), externals or helpers, then entities and enumerations.
Operations follow the sequence messages in diagrams/08-sequence (2026-11-03 alignment).
"""


from workspace_class_model import WORKSPACE_PAGES

WORKSPACE_BY_ID = {page["id"]: page for page in WORKSPACE_PAGES}


def C(name, stereo, row, attrs=(), ops=(), literals=()):
    return dict(name=name, stereo=stereo, row=row, attrs=list(attrs), ops=list(ops), literals=list(literals))


def ref(name, row=1, stereo='service'):
    """Class owned by another group; drawn with its name only."""
    return dict(name=name, stereo=stereo, row=row, attrs=[], ops=[], literals=[], ref=True)


def R(source, target, label='', kind='dependency', mult=None):
    return dict(source=source, target=target, label=label, kind=kind, mult=mult)


ACCESS = '+ require_role(user : User, project_id : UUID, action : Action) : void'
PUSH = '+ push_update(event : DomainEvent) : void'

PAGES = [
    dict(id='authentication-account', name='Authentication & Account', classes=[
        C('AuthenticationController', 'controller', 0, ops=[
            '+ request_email_code(email : String) : void',
            '+ sign_in_with_code(input : EmailCode) : Session',
            '+ sign_in_with_google(code : String) : Session',
            '+ current_session(token : String) : User',
            '+ complete_onboarding(input : ProfileInput) : User',
            '+ update_profile(input : ProfileInput) : User',
            '+ sign_out(session_id : UUID) : void']),
        C('AuthenticationService', 'service', 1, ops=[
            '+ request_code(email : String) : void',
            '+ verify_code(input : EmailCode) : Session',
            '+ sign_in_google(code : String) : Session',
            '+ validate_session(token : String) : User',
            '+ revoke_session(session_id : UUID) : void',
            '- resolve_user(email : String) : User']),
        C('AccountService', 'service', 1, ops=[
            '+ complete_onboarding(input : ProfileInput) : User',
            '+ update_profile(input : ProfileInput) : User']),
        C('AuthorizationService', 'service', 1, ops=[ACCESS, '+ can_read_metadata(user : User) : Boolean']),
        C('GoogleIdentityProvider', 'external', 1, ops=[
            '+ authorize(client_id : String, scope : String) : AuthorizationCode',
            '+ verify_identity(code : String) : Identity']),
        C('EmailDelivery', 'external', 1, ops=['+ send_code(email : String, code : String) : void']),
        C('User', 'entity', 2, attrs=[
            '- id : UUID',
            '- status : String',
            '- email : String',
            '- display_name : String [0..1]']),
        C('Session', 'entity', 2, attrs=[
            '- id : UUID',
            '- user_id : UUID',
            '- status : String',
            '- expires_at : DateTime']),
        C('IdentityLink', 'entity', 2, attrs=[
            '- id : UUID',
            '- user_id : UUID',
            '- status : String',
            '- provider : String']),
        C('Membership', 'entity', 2, attrs=[
            '- id : UUID',
            '- tenant_id : UUID',
            '- user_id : UUID',
            '- project_id : UUID',
            '- status : String',
            '- valid_from : DateTime',
            '- valid_until : DateTime [0..1]',
            '- reason : String',
            '- granted_by : UUID']),
        C('RoleGrant', 'entity', 2, attrs=[
            '- id : UUID',
            '- user_id : UUID',
            '- membership_id : UUID',
            '- status : String',
            '- valid_from : DateTime',
            '- valid_until : DateTime [0..1]',
            '- reason : String',
            '- granted_by : UUID',
            '- role : ProjectRole']),
        C('ProjectRole', 'enumeration', 2, literals=[
            'project_manager',
            'researcher',
            'reviewer']),
    ], relations=[
        R('AuthenticationController', 'AuthenticationService', 'signs in / out'),
        R('AuthenticationController', 'AccountService', 'updates profile'),
        R('AuthenticationController', 'AuthorizationService', 'checks access'),
        R('AuthenticationService', 'GoogleIdentityProvider', 'verifies identity'),
        R('AuthenticationService', 'EmailDelivery', 'sends code'),
        R('AuthenticationService', 'Session', 'manages sessions'),
        R('AuthenticationService', 'User', 'resolves verified email'),
        R('AuthenticationService', 'IdentityLink', 'links Google identity'),
        R('AccountService', 'User', 'updates'),
        R('AuthorizationService', 'Membership', 'reads memberships'),
        R('AuthorizationService', 'RoleGrant', 'checks project role'),
        R('User', 'Session', 'sessions', 'composition', ('1', '0..*')),
        R('User', 'IdentityLink', 'identity links', 'composition', ('1', '0..*')),
        R('User', 'Membership', 'memberships', 'association', ('1', '0..*')),
        R('Membership', 'RoleGrant', 'role grants', 'association', ('1', '0..*')),
        R('RoleGrant', 'ProjectRole', 'uses type'),
    ]),

    dict(id='project-workspace', name='Project Workspace', classes=[
        C('ProjectController', 'controller', 0, ops=[
            '+ create(input : ProjectInput) : Project',
            '+ list_projects() : Project [0..*]',
            '+ get_overview(project_id : UUID) : ProjectOverview',
            '+ update(project_id : UUID, input : ProjectInput) : void',
            '+ archive(project_id : UUID) : void',
            '+ complete(project_id : UUID) : void',
            '+ delete_project(project_id : UUID, confirmation : String) : void',
            '+ transfer_ownership(project_id : UUID, user_id : UUID) : void',
            '+ invite_member(project_id : UUID, email : String, role : ProjectRole) : Invitation',
            '+ change_role(member_id : UUID, role : ProjectRole) : void',
            '+ remove_member(member_id : UUID) : void',
            '+ accept_invitation(invitation_id : UUID) : Membership',
            '+ decline_invitation(invitation_id : UUID) : void',
            '+ resend_invitation(invitation_id : UUID) : void',
            '+ cancel_invitation(invitation_id : UUID) : void',
            '+ upload_document(project_id : UUID, input : DocumentInput) : Document',
            '+ list_documents(project_id : UUID) : Document [0..*]',
            '+ download_document(document_id : UUID) : File',
            '+ delete_document(document_id : UUID) : void',
            '+ set_notification_preferences(project_id : UUID, input : PreferencesInput) : void',
            '+ list_activity(project_id : UUID, filter : ActivityFilter) : AuditEvent [0..*]']),
        C('ProjectService', 'service', 1, ops=[
            '+ create(input : ProjectInput) : Project',
            '+ list_for_user(user_id : UUID) : Project [0..*]',
            '+ get_overview(project_id : UUID) : ProjectOverview',
            '+ update(project_id : UUID, input : ProjectInput) : void',
            '+ archive(project_id : UUID) : void',
            '+ complete(project_id : UUID) : void',
            '+ delete(project_id : UUID) : void',
            '+ list_activity(project_id : UUID, filter : ActivityFilter) : AuditEvent [0..*]',
            '- record_change(action : String) : void']),
        C('MembershipService', 'service', 1, ops=[
            '+ change_role(member_id : UUID, role : ProjectRole) : void',
            '+ remove(member_id : UUID) : void',
            '+ transfer_ownership(project_id : UUID, user_id : UUID) : void',
            '- require_active_manager(project_id : UUID) : void']),
        C('InvitationService', 'service', 1, ops=[
            '+ invite(project_id : UUID, email : String, role : ProjectRole) : Invitation',
            '+ accept(invitation_id : UUID) : Membership',
            '+ decline(invitation_id : UUID) : void',
            '+ resend(invitation_id : UUID) : void',
            '+ cancel(invitation_id : UUID) : void',
            '- reject_expired(invitation : Invitation) : void']),
        C('DocumentService', 'service', 1, ops=[
            '+ add(project_id : UUID, input : DocumentInput) : Document',
            '+ list(project_id : UUID) : Document [0..*]',
            '+ download(document_id : UUID) : File',
            '+ delete(document_id : UUID) : void']),
        ref('AuthorizationService'), ref('AuthenticationService'),
        ref('NotificationPreferenceService'),
        C('Project', 'entity', 2, attrs=[
            '- id : UUID',
            '- tenant_id : UUID',
            '- project_template_id : UUID',
            '- name : String',
            '- status : ProjectStatus']),
        C('ProjectStatus', 'enumeration', 2, literals=[
            'active',
            'completed',
            'archived']),
        C('User', 'entity', 2, attrs=[
            '- id : UUID',
            '- status : String',
            '- email : String']),
        C('Membership', 'entity', 2, attrs=[
            '- id : UUID',
            '- tenant_id : UUID',
            '- user_id : UUID',
            '- project_id : UUID',
            '- status : String',
            '- valid_from : DateTime',
            '- valid_until : DateTime [0..1]',
            '- reason : String',
            '- granted_by : UUID']),
        C('Invitation', 'entity', 2, attrs=[
            '- id : UUID',
            '- project_id : UUID',
            '- status : String',
            '- email : String',
            '- expires_at : DateTime']),
        C('BudgetAccount', 'entity', 2, attrs=[
            '- id : UUID',
            '- project_id : UUID',
            '- status : String',
            '- monthly_limit : Decimal']),
        C('NotificationPreference', 'entity', 2, attrs=[
            '- id : UUID',
            '- user_id : UUID',
            '- status : String']),
        C('ActivityProjection', 'entity', 2, attrs=[
            '- id : UUID',
            '- project_id : UUID',
            '- last_event_position : Integer']),
        C('AuditEvent', 'entity', 2, attrs=[
            '- id : UUID',
            '- user_id : UUID',
            '- audit_checkpoint_id : UUID',
            '- action : String',
            '- time : DateTime']),
    ], relations=[
        R('ProjectController', 'ProjectService', 'manages projects'),
        R('ProjectController', 'MembershipService', 'manages members'),
        R('ProjectController', 'InvitationService', 'manages invitations'),
        R('ProjectController', 'DocumentService', 'manages documents'),
        R('ProjectController', 'AuthorizationService', 'checks access'),
        R('ProjectController', 'AuthenticationService', 'validates session'),
        R('ProjectController', 'NotificationPreferenceService', 'sets preferences'),
        R('ProjectService', 'Project', 'manages'),
        R('ProjectService', 'AuditEvent', 'records changes'),
        R('ProjectService', 'ActivityProjection', 'lists activity'),
        R('MembershipService', 'Membership', 'maintains'),
        R('InvitationService', 'Invitation', 'issues / resolves'),
        R('NotificationPreferenceService', 'NotificationPreference', 'updates'),
        R('Project', 'ProjectStatus', 'uses type'),
        R('Project', 'Membership', 'memberships', 'association', ('1', '0..*')),
        R('Membership', 'User', 'member', 'association', ('0..*', '1')),
        R('Project', 'Invitation', 'invitations', 'composition', ('1', '0..*')),
        R('Project', 'BudgetAccount', 'budget', 'association', ('1', '1')),
    ]),

    dict(id='data-management', name='Data Management', classes=[
        C('DataController', 'controller', 0, ops=[
            '+ upload(input : UploadInput) : DataFileVersion',
            '+ get_dataset(dataset_id : UUID) : DatasetDetail',
            '+ rename_dataset(dataset_id : UUID, name : String) : void',
            '+ delete_dataset(dataset_id : UUID) : void',
            '+ upload_version(dataset_id : UUID, input : UploadInput) : DataFileVersion',
            '+ preview(version_id : UUID) : TablePreview',
            '+ download(version_id : UUID) : File',
            '+ import_data(connection_id : UUID) : DataFileVersion',
            '+ browse_connection(connection_id : UUID, schema : String) : TableRef [0..*]',
            '+ preview_source(connection_id : UUID, source : AnySource) : TablePreview',
            '+ rename_connection(connection_id : UUID, name : String) : void',
            '+ test_connection(connection_id : UUID) : CheckResult',
            '+ delete_connection(connection_id : UUID) : void',
            '+ connect_google(project_id : UUID) : Connector',
            '+ request_pairing_code(project_id : UUID) : PairingCode',
            '+ pair_node(code : String) : Connector',
            '+ propose_datasets(node_id : UUID, manifests : Manifest [1..*]) : void',
            '+ revoke_node(node_id : UUID) : void', PUSH]),
        C('DataService', 'service', 1, ops=[
            '+ create_dataset(input : DatasetInput) : DataSource',
            '+ get_detail(dataset_id : UUID) : DatasetDetail',
            '+ rename(dataset_id : UUID, name : String) : void',
            '+ delete(dataset_id : UUID) : void',
            '+ add_version(dataset_id : UUID, input : UploadInput) : DataFileVersion',
            '+ preview(version_id : UUID) : TablePreview',
            '+ download(version_id : UUID) : File',
            '+ import_data(connection : Connector) : DataFileVersion',
            '+ browse(connection_id : UUID, schema : String) : TableRef [0..*]',
            '+ preview_source(connection_id : UUID, source : AnySource) : TablePreview',
            '+ rename_connection(connection_id : UUID, name : String) : void',
            '+ test_connection(connection_id : UUID) : CheckResult',
            '+ delete_connection(connection_id : UUID) : void',
            '+ authorize_google(project_id : UUID) : Connector',
            '- block_internal_hosts(uri : String) : void']),
        C('DatasetVersionService', 'service', 1, ops=[
            '+ create(dataset_id : UUID, source : String) : DataFileVersion',
            '+ verify_hash(version : DataFileVersion) : Boolean',
            '- prevent_overwrite(version_id : UUID) : void']),
        ref('AuthorizationService'), ref('SecretService'),
        ref('GoogleIdentityProvider', stereo='external'),
        C('ConnectorFactory', 'interface', 2, ops=['+ __call__(kind : String, config : Map, secret : Map) : SourceConnector']),
        C('SourceConnector', 'interface', 2, ops=[
            '+ test() : void',
            '+ list_tables(schema : String, search : String [0..1], limit : Integer) : TableRef [0..*]',
            '+ list_columns(schema : String, table : String) : Column [0..*]',
            '+ open_rows(source : AnySource, max_rows : Integer [0..1]) : AsyncContext<RowStream>']),
        C('GoogleSheetsConnector', 'service', 2, ops=[
            '+ test() : void',
            '+ list_tables(schema : String, search : String [0..1], limit : Integer) : TableRef [0..*]',
            '+ list_columns(schema : String, table : String) : Column [0..*]',
            '+ open_rows(source : AnySource, max_rows : Integer [0..1]) : AsyncContext<RowStream>']),
        C('DataSource', 'entity', 3, attrs=[
            '- id : UUID',
            '- connector_id : UUID',
            '- status : String',
            '- name : String']),
        C('DataVersionRef', 'entity', 3, attrs=[
            '- id : UUID',
            '- data_source_id : UUID',
            '- core_id : UUID',
            '- core_version : Integer',
            '- digest : String']),
        C('DataFileVersion', 'entity', 3, attrs=[
            '- id : UUID',
            '- data_version_ref_id : UUID',
            '- status : String']),
        C('Connector', 'entity', 3, attrs=[
            '- id : UUID',
            '- service_principal_id : UUID',
            '- status : String']),
        C('DataUseGrant', 'entity', 3, attrs=[
            '- id : UUID',
            '- project_id : UUID',
            '- data_source_id : UUID',
            '- status : String',
            '- valid_from : DateTime',
            '- valid_until : DateTime [0..1]',
            '- reason : String',
            '- granted_by : UUID']),
        C('AuditEvent', 'entity', 3, attrs=[
            '- id : UUID',
            '- user_id : UUID',
            '- audit_checkpoint_id : UUID',
            '- action : String',
            '- time : DateTime']),
    ], relations=[
        R('DataController', 'DataService', 'manages datasets'),
        R('DataController', 'AuthorizationService', 'checks access'),
        R('DataService', 'DatasetVersionService', 'creates versions'),
        R('DataService', 'SecretService', 'seals credentials'),
        R('DataService', 'ConnectorFactory', 'uses factory'),
        R('DataService', 'GoogleIdentityProvider', 'authorizes Google source'),
        R('ConnectorFactory', 'SourceConnector', 'creates connector'),
        R('GoogleSheetsConnector', 'SourceConnector', 'implements', 'realization'),
        R('DataService', 'DataSource', 'manages'),
        R('DataService', 'Connector', 'imports through'),
        R('DataService', 'DataUseGrant', 'checks data use'),
        R('DatasetVersionService', 'DataFileVersion', 'creates / verifies'),
        R('DatasetVersionService', 'DataVersionRef', 'references version'),
        R('DataSource', 'DataVersionRef', 'versions', 'composition', ('1', '0..*')),
        R('DataVersionRef', 'DataFileVersion', 'stored file', 'association', ('1', '0..1')),
        R('Connector', 'DataSource', 'sources', 'association', ('1', '0..*')),
        R('DataSource', 'DataUseGrant', 'use grants', 'association', ('1', '0..*')),
    ]),

    WORKSPACE_BY_ID['research-run-orchestration'],

    WORKSPACE_BY_ID['research-engines'],

    WORKSPACE_BY_ID['ai-principal-investigator'],

    dict(id='notifications-integrations', name='Notifications & Integrations', classes=[
        C('CollaborationController', 'controller', 0, ops=[
            '+ list_notifications() : Notification [0..*]',
            '+ mark_read(notification_id : UUID) : void',
            '+ mark_all_read() : void',
            '+ set_preferences(input : PreferencesInput) : void',
            '+ list_inbox() : DecisionTask [0..*]',
            '+ list_review_queue() : ReviewItem [0..*]', PUSH]),
        C('NotificationService', 'service', 1, ops=[
            '+ create(event : ProjectEvent) : Notification',
            '+ list_for_user(user_id : UUID) : Notification [0..*]',
            '+ mark_read(notification_id : UUID) : void',
            '+ mark_all_read(user_id : UUID) : void',
            '+ retry_email(email_id : UUID) : void',
            '- allow_external_notice(item : DecisionTask) : Boolean',
            '- select_authorized_recipients(item : DecisionTask) : UUID [0..*]']),
        C('NotificationPreferenceService', 'service', 1, ops=[
            '+ update(input : PreferencesInput) : NotificationPreference',
            '+ resolve_for_project(project_id : UUID) : NotificationPreference']),
        C('CommentService', 'service', 1, ops=[
            '+ add(input : CommentInput) : Discussion',
            '+ list(object_ref : ObjectRef) : Discussion [0..*]',
            '+ edit(comment_id : UUID, text : String) : void',
            '+ delete(comment_id : UUID) : void',
            '- require_project_role(actor_id : UUID) : void']),
        C('ReviewService', 'service', 1, ops=['+ list_queue(user_id : UUID) : ReviewItem [0..*]']),
        ref('AuthorizationService'), ref('AuthenticationService'), ref('DecisionService'),
        C('Notification', 'entity', 2, attrs=[
            '- id : UUID',
            '- user_id : UUID',
            '- last_event_position : Integer',
            '- kind : String',
            '- read_at : DateTime [0..1]']),
        C('DeliveryAttempt', 'entity', 2, attrs=[
            '- id : UUID',
            '- notification_id : UUID',
            '- channel : String']),
        C('NotificationPreference', 'entity', 2, attrs=[
            '- id : UUID',
            '- user_id : UUID',
            '- status : String']),
        C('Discussion', 'entity', 2, attrs=[
            '- id : UUID',
            '- scientific_object_ref_id : UUID',
            '- status : String',
            '- text : String']),
        C('ReviewComment', 'entity', 2, attrs=[
            '- id : UUID',
            '- review_assignment_id : UUID',
            '- status : String']),
        C('Membership', 'entity', 2, attrs=[
            '- id : UUID',
            '- tenant_id : UUID',
            '- user_id : UUID',
            '- project_id : UUID',
            '- status : String',
            '- valid_from : DateTime',
            '- valid_until : DateTime [0..1]',
            '- reason : String',
            '- granted_by : UUID']),
    ], relations=[
        R('CollaborationController', 'NotificationService', 'reads / marks read'),
        R('CollaborationController', 'NotificationPreferenceService', 'sets preferences'),
        R('CollaborationController', 'ReviewService', 'lists review queue'),
        R('CollaborationController', 'DecisionService', 'lists inbox'),
        R('CollaborationController', 'AuthorizationService', 'checks access'),
        R('CollaborationController', 'AuthenticationService', 'validates session'),
        R('NotificationService', 'NotificationPreferenceService', 'resolves settings'),
        R('NotificationService', 'Notification', 'creates / marks read'),
        R('NotificationService', 'DeliveryAttempt', 'queues / retries'),
        R('NotificationPreferenceService', 'NotificationPreference', 'updates'),
        R('CommentService', 'Discussion', 'anchors'),
        R('ReviewService', 'ReviewComment', 'lists queue'),
        R('ReviewService', 'Membership', 'reads memberships'),
        R('Notification', 'DeliveryAttempt', 'deliveries', 'composition', ('1', '0..*')),
        R('Discussion', 'Membership', 'author', 'association', ('0..*', '1')),
    ]),

    dict(id='administration-monitoring', name='Administration & Monitoring', classes=[
        C('AdministrationController', 'controller', 0, ops=[
            '+ manage_users(input : UserAdminInput) : void',
            '+ get_user_detail(user_id : UUID) : UserDetail',
            '+ grant_tenant_admin(user_id : UUID) : void',
            '+ revoke_tenant_admin(user_id : UUID) : void',
            '+ list_all_projects() : ProjectMetadata [0..*]',
            '+ configure_model(input : ModelInput) : void',
            '+ configure_engine(input : EngineInput) : void',
            '+ view_overview() : PlatformOverview',
            '+ view_usage(filter : UsageFilter) : UsageReport',
            '+ view_audit(filter : AuditFilter) : AuditEvent [0..*]',
            '+ view_logs(filter : LogFilter) : LogEntry [0..*]',
            '+ view_health() : HealthSnapshot',
            '+ acknowledge_alert(alert_id : UUID) : void',
            '+ view_metrics(run_id : UUID) : OperatingMetrics', PUSH]),
        C('AdministrationService', 'service', 1, ops=[
            '+ update_user(input : UserAdminInput) : User',
            '+ get_user_detail(user_id : UUID) : UserDetail',
            '+ grant_tenant_admin(user_id : UUID) : void',
            '+ revoke_tenant_admin(user_id : UUID) : void',
            '+ list_project_metadata() : ProjectMetadata [0..*]',
            '+ configure_model(input : ModelInput) : ModelOffering',
            '+ configure_engine(input : EngineInput) : void',
            '+ set_default_budget(amount : Decimal) : void',
            '+ require_tenant_admin(user_id : UUID) : void']),
        C('SecretService', 'service', 1, ops=[
            '+ seal(value : String) : CredentialRef',
            '+ rotate(ref : CredentialRef, value : String) : void',
            '+ resolve_for_execution(ref : CredentialRef) : Secret',
            '- prevent_secret_disclosure() : void']),
        C('MonitoringService', 'service', 1, ops=[
            '+ overview() : PlatformOverview',
            '+ usage(filter : UsageFilter) : UsageReport',
            '+ read_audit(filter : AuditFilter) : AuditEvent [0..*]',
            '+ logs(filter : LogFilter) : LogEntry [0..*]',
            '+ health() : HealthSnapshot',
            '+ acknowledge_alert(alert_id : UUID) : void',
            '+ metrics(run_id : UUID) : OperatingMetrics',
            '+ on_monitoring_event(event : MonitoringEvent) : void',
            '+ require_models_and_credentials(run_id : UUID) : void']),
        C('ModelProvider', 'external', 1, ops=['+ test_model(profile_ref : CredentialRef) : CheckResult']),
        C('IdentityService', 'service', 1, ops=[
            '+ request_role_change(user_id : UUID, change : RoleChange) : ApprovalRequest',
            '+ apply_receipt(receipt : AuthorityReceipt) : void']),
        C('ApprovalService', 'service', 1, ops=[
            '+ create_approval_request(kind : String, digest : String) : ApprovalRequest',
            '+ vote(request_id : UUID) : AuthorityReceipt']),
        C('Tenant', 'entity', 2, attrs=[
            '- id : UUID',
            '- status : String']),
        C('User', 'entity', 2, attrs=[
            '- id : UUID',
            '- status : String',
            '- email : String',
            '- is_tenant_admin : Boolean']),
        C('Provider', 'entity', 2, attrs=[
            '- id : UUID',
            '- status : String']),
        C('ModelOffering', 'entity', 2, attrs=[
            '- id : UUID',
            '- provider_id : UUID',
            '- status : String']),
        C('CredentialRef', 'entity', 2, attrs=[
            '- id : UUID',
            '- status : String']),
        C('CredentialBinding', 'entity', 2, attrs=[
            '- id : UUID',
            '- credential_ref_id : UUID',
            '- project_id : UUID',
            '- status : String',
            '- valid_from : DateTime',
            '- valid_until : DateTime [0..1]',
            '- reason : String',
            '- granted_by : UUID']),
        C('CredentialLease', 'entity', 2, attrs=[
            '- id : UUID',
            '- credential_binding_id : UUID']),
        C('RunAttempt', 'entity', 2, attrs=[
            '- id : UUID',
            '- run_request_id : UUID',
            '- status : String']),
        C('RunTimelineEntry', 'entity', 2, attrs=[
            '- id : UUID',
            '- run_request_id : UUID',
            '- run_plan_step_id : UUID']),
        C('UsageEvent', 'entity', 2, attrs=[
            '- id : UUID',
            '- run_attempt_id : UUID']),
        C('LedgerEntry', 'entity', 2, attrs=[
            '- id : UUID',
            '- usage_event_id : UUID',
            '- budget_reservation_id : UUID']),
        C('AuditEvent', 'entity', 2, attrs=[
            '- id : UUID',
            '- user_id : UUID',
            '- audit_checkpoint_id : UUID',
            '- action : String',
            '- time : DateTime']),
        C('AuditCheckpoint', 'entity', 2, attrs=[
            '- id : UUID']),
        C('Incident', 'entity', 2, attrs=[
            '- id : UUID',
            '- status : String']),
    ], relations=[
        R('AdministrationController', 'AdministrationService', 'configures platform'),
        R('AdministrationController', 'MonitoringService', 'reads operation'),
        R('AdministrationController', 'IdentityService', 'changes Tenant Admin'),
        R('IdentityService', 'ApprovalService', 'requests approval'),
        R('AdministrationService', 'SecretService', 'seals keys'),
        R('AdministrationService', 'ModelProvider', 'tests model'),
        R('AdministrationService', 'User', 'manages accounts'),
        R('AdministrationService', 'ModelOffering', 'configures models'),
        R('SecretService', 'CredentialBinding', 'binds credential'),
        R('SecretService', 'CredentialRef', 'seals / rotates'),
        R('SecretService', 'CredentialLease', 'leases to run'),
        R('MonitoringService', 'RunAttempt', 'checks before start'),
        R('MonitoringService', 'RunTimelineEntry', 'records failure'),
        R('MonitoringService', 'UsageEvent', 'reads usage'),
        R('MonitoringService', 'LedgerEntry', 'reads charges'),
        R('MonitoringService', 'AuditEvent', 'reads audit'),
        R('MonitoringService', 'AuditCheckpoint', 'verifies chain'),
        R('MonitoringService', 'Incident', 'raises / acknowledges'),
        R('Tenant', 'User', 'users', 'association', ('1', '0..*')),
        R('Provider', 'ModelOffering', 'offerings', 'composition', ('1', '0..*')),
        R('CredentialRef', 'CredentialBinding', 'bindings', 'association', ('1', '0..*')),
        R('CredentialRef', 'CredentialLease', 'leases', 'association', ('1', '0..*')),
        R('UsageEvent', 'LedgerEntry', 'charges', 'association', ('1', '0..*')),
        R('AuditCheckpoint', 'AuditEvent', 'covers', 'association', ('1', '0..*')),
    ]),
]
