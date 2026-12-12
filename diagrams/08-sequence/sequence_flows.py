"""Reviewable interaction definitions; Report7 III/IV are the business source."""
import re


def slug(title):
    return re.sub(r'[^A-Za-z0-9]+', '-', title).strip('-')


def call(sender, receiver, label, result):
    return [{'from': sender, 'to': receiver, 'label': label},
            {'from': receiver, 'to': sender, 'label': result, 'reply': True}]


def db(label, result='Stored result'):
    return call('s', 'd', label, result)


def alt(*branches):
    return {'branches': list(branches)}


def opt(guard, body):
    return {'kind': 'opt', 'guard': guard, 'body': body}


def loop(guard, body):
    return {'kind': 'loop', 'guard': guard, 'body': body}


def event(sender, receiver, label):
    return {'from': sender, 'to': receiver, 'label': label, 'async': True}


def finish(result, display):
    return [{'from': 's', 'to': 'c', 'label': result, 'reply': True},
            {'from': 'c', 'to': 'w', 'label': result, 'reply': True},
            {'from': 'w', 'to': 'u', 'label': display, 'reply': True}]


def flow(title, slot, source, actor, controller, service, operation, steps, **kw):
    return dict(title=title, slug=slug(title), slot=slot, source=f'{slot}; {source}',
                actor=actor, controller=controller, service=service, operation=operation,
                trigger=kw.pop('trigger', title), steps=steps, **kw)


def project(title, slot, operation, steps, actor='Project Manager', service='ProjectService', **kw):
    return flow(title, slot, f'III 3.3.{int(slot.split(".")[-1])-1}; IV 3.2', actor,
                'ProjectController', service, operation, steps, **kw)


def data(title, slot, operation, steps, actor='Researcher', service='DataService', **kw):
    return flow(title, slot, 'III 3.4; IV 3.3; FR-09–12', actor,
                'DataController', service, operation, steps, **kw)


def run(title, slot, operation, steps, actor='Researcher', service='RunOrchestrator', **kw):
    return flow(title, slot, 'III 3.5; IV 3.4', actor,
                'RunController', service, operation, steps, **kw)


def pi(title, slot, operation, steps, actor='Researcher', service='DecisionService', **kw):
    return flow(title, slot, 'IV 3.6; FR-25–36, FR-262–266', actor,
                'DecisionController', service, operation, steps, **kw)


def admin(title, slot, operation, steps, service='AdministrationService', actor='Tenant Admin', **kw):
    return flow(title, slot, 'III 3.9; IV 3.8; FE-17', actor,
                'AdministrationController', service, operation, steps, **kw)


# Tabs added 2026-11-03 from FA26SE115_Report7 (3).md (III restructured in Report7 (2)).
LOCAL_SOURCE = 'Report7 (3) III 3.8; FR-79–87, FR-110, FR-230–242'


def denied():
    return [{'from': 'c', 'to': 'w', 'label': 'Access rejected', 'reply': True},
            {'from': 'w', 'to': 'u', 'label': 'Show unavailable', 'reply': True}]


def choice(guard, entry, operation, steps=(), **kw):
    """One user choice: its own controller entry and service operation (class model)."""
    return dict(guard=guard, entry=entry, operation=operation, steps=list(steps), **kw)


def guarded(action, body):
    """Permission check before the protected body, per rule.md (Fragment và luồng lỗi)."""
    return [{'from': 'c', 'to': 'a', 'label': 'require_project_access(principal, project_id)'},
            {'from': 'a', 'to': 'c', 'label': 'Access check result', 'reply': True},
            alt(('[access denied]', denied()), ('[else: access allowed]', body))]


GROUPS = [
    dict(folder='01-authentication-account', slug='Authentication-Account',
         title='Authentication & Account', flows=[
        flow('Sign In With Email Code', 'IV 3.1.2', 'III 3.2.1; FR-01', 'User',
             'AuthenticationController', 'AuthenticationService', 'issue_sign_in(user)', [],
             public=True, participants={'e': ': EmailSender'}, custom_tree=[
                 {'from': 'u', 'to': 'w', 'label': 'Enter email and request code'},
                 {'from': 'w', 'to': 'c', 'label': 'start_email_sign_in(body)'},
                 {'from': 'c', 'to': 's', 'label': 'issue_sign_in(user)'},
                 db('find_user(email)', 'user or none'),
                 opt('[no account and may_sign_up(email)]', [db('add(user)', 'user')]),
                 db('issue_code(user, purpose)', 'code and link token'),
                 call('s', 'e', 'send(to, subject, text, html)', 'accepted'),
                 finish('VerificationPending', 'Show Verify code (SC-02)'),
                 {'from': 'u', 'to': 'w', 'label': 'Enter code received by email'},
                 {'from': 'w', 'to': 'c', 'label': 'verify_email_code(body)'},
                 {'from': 'c', 'to': 's', 'label': 'check_code(user, purpose, code)'},
                 db('find_user(email)', 'user'),
                 alt(('[code invalid or expired]', finish('invalid code', 'Show invalid / expired code')),
                     ('[else: code valid]', [
                         db('clear_code(user, purpose)', 'code consumed'),
                         db('start_session(user)', 'AuthSession'),
                         finish('SessionResult', 'Show signed-in state')]))]),
        flow('Sign In With Google', 'IV 3.1.3', 'III 3.2.2; FR-146', 'User',
             'AuthenticationController', 'AuthenticationService', 'exchange(code)', [
                 call('s', 'g', 'request_token(code)', 'GoogleIdentity or error'),
                 alt(('[identity invalid or email not verified]', []),
                     ('[else: verified email]', [
                         db('find_user(google_subject, email)', 'user or none'),
                         opt('[first sign-in]', [db('add(user)', 'user')]),
                         db('start_session(user)', 'AuthSession')]))],
             public=True, google_consent=True, participants={'g': ': GoogleOAuth'},
             trigger='Complete Google authorization and return code'),
        flow('Complete Onboarding and Update Profile', 'IV 3.1.4', 'III 3.2.3', 'User',
             'AuthenticationController', 'AccountService', 'record_profile_update(user, display_name)', [],
             session_only=True, trigger='Submit display name or avatar', choices=[
                 choice('[profile or first onboarding]', 'update_my_profile(body)',
                        'record_profile_update(user, display_name)',
                        [db('flush()', 'profile saved; onboarded_at set on first save')]),
                 choice('[avatar]', 'upload_my_avatar(file)', 'replace_avatar(user, file)',
                        [db('flush()', 'avatar saved')])]),
        flow('Sign Out', 'IV 3.1.5', 'III 3.2.4', 'User',
             'AuthenticationController', 'AuthenticationService', 'clear_session_cookie(response, settings)',
             entry='logout()', steps=[db('flush()', 'session revoked')], session_only=True,
             display='Return to sign-in page'),
        flow('View Unauthorized and Session Expired Pages', 'IV 3.1.6', 'III 3.2.5; FR-02, FR-151',
             'User', 'AuthenticationController', 'AuthenticationService', 'get_principal(request, db)',
             entry='me()', steps=[
                 db('select(AuthSession)', 'session or none'),
                 alt(('[session expired or missing]', finish('401 unauthorized', 'Show sign-in required')),
                     ('[authenticated but action denied]', finish('403 forbidden', 'Show unavailable without project disclosure')),
                     ('[session and permission valid]', finish('Principal', 'Continue to authorized page')))],
             public=True, terminal_branches=True,
             display='Show sign-in / unavailable page or continue', trigger='Open a protected page'),
    ]),
    dict(folder='02-project-workspace', slug='Project-Workspace', title='Project Workspace', flows=[
        project('Create Project', 'IV 3.2.2', 'add(project, membership)', entry='create_project(body)', steps=[
            alt(('[input invalid]', []), ('[else: input valid]', [
                db('add(project, membership)', 'project and manager membership'),
                db('record_audit(project created)', 'audit entry'),
                db('flush()', 'project')]))], actor='User', session_only=True, result='ProjectItem'),
        project('View Project List and Overview', 'IV 3.2.3', 'list_projects(query)', [], actor='User', session_only=True,
                trigger='Open projects', choices=[
                    choice('[project list]', 'list_projects(query)', 'paginated(query)',
                           [db('execute(query)', 'projects with membership or pending invitation')]),
                    choice('[project selected]', 'get_project_route(project_id)', 'project_access(principal, project_id)',
                           [db('get(project)', 'ProjectItem')])]),
        project('Update Archive or Complete Project', 'IV 3.2.4', 'update_project(project_id, body)', [],
                trigger='Edit, archive or complete project', choices=[
                    choice('[edit selected]', 'update_project(project_id, body)', 'ensure_writable_project(project)', [
                        db('_manage_project(project_id)', 'project'),
                        alt(('[project archived]', []), ('[else: writable]', [
                            db('record_audit(project updated)', 'audit entry'),
                            db('flush()', 'project updated')]))]),
                    choice('[archive selected]', 'archive_project(project_id)', 'active_run_filter(project)', [
                        db('_manage_project(project_id)', 'project'),
                        alt(('[already archived]', []), ('[else: not archived]', [
                            db('record_audit(project archived)', 'audit entry'),
                            db('flush()', 'project archived')]))]),
                    choice('[complete selected]', 'complete_project(project_id)', 'ensure_writable_project(project)', [
                        db('scalar(active_run_filter)', 'active run count'),
                        alt(('[archived or active run]', []), ('[else: no active run]', [
                            db('record_audit(project completed)', 'audit entry'),
                            db('flush()', 'project completed')]))])]),
        project('Manage Members and Invitations', 'IV 3.2.5', 'update_project_member_role(project_id, user_id, body)', [],
                service='MembershipService', participants={'e': ': EmailSender'},
                trigger='Invite, change role or remove member', choices=[
                    choice('[invite]', 'add_project_member(project_id, body)', 'ensure_invitable_email(email)', [
                        db('lock_project_scope(project_id)', 'project locked'),
                        alt(('[archived or email not invitable]', []), ('[else: invite allowed]', [
                            db('add(invitation)', 'pending invitation'),
                            call('s', 'e', '_send_invitation(invitation)', 'accepted')]))]),
                    choice('[change role]', 'update_project_member_role(project_id, user_id, body)', 'active_manager_count(project)', [
                        db('_locked_member(project_id, user_id)', 'membership'),
                        alt(('[archived or last active PM loses role]', []), ('[else: change permitted]', [
                            db('flush()', 'role updated'),
                            db('record_audit(member role changed)', 'audit entry')]))]),
                    choice('[remove member]', 'remove_project_member(project_id, user_id)', 'active_manager_count(project)', [
                        db('_locked_member(project_id, user_id)', 'membership'),
                        alt(('[archived or last active PM]', []), ('[else: removal permitted]', [
                            db('drop_preferences(membership)', 'member removed'),
                            db('record_audit(member removed)', 'audit entry')]))])]),
        project('Manage Documents', 'IV 3.2.6', 'store.put(key, file)', [], actor='Researcher', service='DocumentService',
                participants={'f': ': FileStore'}, trigger='Upload, download or delete document', choices=[
                    choice('[upload]', 'upload_project_file(project_id, file)', '_check_upload(file)', [
                        alt(('[archived or file invalid]', []), ('[else: writable and valid]', [
                            call('s', 'f', 'put(key, file)', 'stored'),
                            db('add(project_file)', 'file record'),
                            db('record_audit(file uploaded)', 'audit entry')]))]),
                    choice('[download]', 'download_project_file(project_id, file_id)', '_get_file(project_id, file_id)', [
                        db('get(project_file)', 'file record'),
                        call('s', 'f', 'open(key)', 'file stream')]),
                    choice('[delete confirmed]', 'delete_project_file(project_id, file_id)', 'ensure_no_legal_hold(project)', [
                        alt(('[archived or legal hold]', []), ('[else: deletion allowed]', [
                            db('delete(project_file)', 'file removed'),
                            db('record_audit(file deleted)', 'audit entry'),
                            call('s', 'f', 'delete(key)', 'removed')]))])]),
        project('Manage Project Integrations and Notification Preferences', 'IV 3.2.7', 'patch_section(project, section, values)', [],
                service='SettingsService', participants={'p': ': PreferenceService'},
                trigger='Change notification channel or groups', choices=[
                    choice('[project notification settings]', 'update_project_settings(project_id, section, body)',
                           'patch_section(project, notifications, values)', [
                        alt(('[project archived]', []), ('[else: writable]', [
                            db('save(settings version)', 'ProjectSettingsData')]))]),
                    choice('[my notification groups]', 'change_my_preferences(project_id, body)', 'patch_preferences(member, body)',
                           to='p', result='NotificationPreference')]),
        project('Accept or Decline Invitation', 'IV 3.2.8', 'accept_invitation(invitation_id)', [],
                actor='User', service='InvitationService', session_only=True, trigger='Respond to invitation', choices=[
                    choice('[accept]', 'accept_invitation(invitation_id)', 'invite_expired(invitation)', [
                        db('_locked_invitation(invitation_id)', 'invitation'),
                        alt(('[expired, cancelled or recipient mismatch]', []), ('[else: valid invitation]', [
                            db('_answer(invitation, accepted)', 'membership active'),
                            db('record_audit(invitation accepted)', 'audit entry')]))]),
                    choice('[decline]', 'decline_invitation(invitation_id)', '_answer(invitation, declined)', [
                        db('_locked_invitation(invitation_id)', 'invitation'),
                        alt(('[expired, cancelled or recipient mismatch]', []), ('[else: valid invitation]', [
                            db('record_audit(invitation declined)', 'invitation declined')]))])]),
        project('Resend or Cancel Invitation', 'IV 3.2.9', 'resend_project_invitation(project_id, user_id)', [],
                service='InvitationService', participants={'e': ': EmailSender'},
                trigger='Resend or cancel pending invitation', choices=[
                    choice('[resend]', 'resend_project_invitation(project_id, user_id)', 'invite_expired(invitation)', [
                        db('_locked_member(project_id, user_id)', 'pending membership'),
                        alt(('[not pending or project archived]', []), ('[else: pending and writable]', [
                            call('s', 'e', '_send_invitation(invitation)', 'accepted'),
                            db('record_audit(invitation resent)', 'audit entry')]))]),
                    choice('[cancel]', 'remove_project_member(project_id, user_id)', 'drop_invitation_notices(membership)', [
                        db('_locked_member(project_id, user_id)', 'pending membership'),
                        alt(('[not pending or project archived]', []), ('[else: pending and writable]', [
                            db('record_audit(invitation cancelled)', 'invitation cancelled')]))])]),
        project('Transfer Ownership', 'IV 3.2.10', 'ensure_writable_project(project)',
                entry='transfer_project_ownership(project_id, body)', steps=[
            db('_owned_project(project_id)', 'project'),
            alt(('[not owner, archived or inactive target]', []), ('[else: transfer eligible]', [
                db('get(membership)', 'target member'),
                db('record_audit(ownership transferred)', 'audit entry'),
                db('flush()', 'new owner')]))], service='MembershipService'),
        project('Delete Project', 'IV 3.2.11', 'ensure_no_legal_hold(project)', entry='delete_project(project_id, body)',
                trigger='Confirm project deletion', participants={'f': ': FileStore'}, steps=[
            db('_owned_project(project_id)', 'project'),
            alt(('[not owner, legal hold or active run]', []), ('[else: deletion allowed]', [
                db('record_audit(project deleted)', 'audit entry'),
                db('delete_project_rows(project)', 'rows deleted'),
                call('s', 'f', 'delete(keys)', 'files removed')]))]),
        project('View Project Activity and Audit Log', 'IV 3.2.12', 'list_activity(project_id, filter)',
                entry='read_activity(project_id, filter)', trigger='Open activity log', steps=[
            db('list_activity(project_id, filter)', 'activity page')], actor='Researcher'),
        project('Configure Project Settings and Monthly Budget', 'IV 3.2.13', 'patch_section(project, section, values)',
                entry='update_project_settings(project_id, section, body)', trigger='Save project settings',
                service='SettingsService', steps=[
            db('_manage_project(project_id)', 'project'),
            alt(('[invalid or archived]', []), ('[else: valid and writable]', [
                db('save(settings version)', 'ProjectSettingsData'),
                db('record_audit(settings changed)', 'audit entry')]))]),
    ]),
]

GROUPS += [
    dict(folder='03-data-management', slug='Data-Management', title='Data Management', flows=[
        data('Upload Dataset', 'IV 3.3.2', 'create_dataset_with_version(project, name, upload)',
             entry='create_dataset(project_id, file)', trigger='Upload tabular file', steps=[
            call('s', 'f', 'receive_csv(file, target)', 'upload or validation error'),
            alt(('[file invalid]', []), ('[else: valid tabular file]', [
                db('add(dataset, version)', 'dataset with first version'),
                db('record_audit(dataset uploaded)', 'audit entry')]))],
             participants={'f': ': FileStore'}, result='DatasetUpload'),
        data('View Dataset Detail', 'IV 3.3.3', '_dataset_item(dataset, versions)', entry='get_dataset(dataset_id)',
             trigger='Open dataset', steps=[
            db('_get_dataset(dataset_id)', 'dataset'),
            db('_latest_versions(dataset)', 'versions with profile and columns')], actor='Researcher', result='DatasetItem'),
        data('Manage Data Connection and Import', 'IV 3.3.4', '_import_csv(connection, source)', [],
             participants={'k': ': SecretBox', 'x': ': SourceConnector'},
             trigger='Save connection or import table', choices=[
                 choice('[save connection]', 'create_connection(project_id, body)', '_check_one_account(body)', [
                     alt(('[name taken or source not allowed]', []), ('[else: connection valid]', [
                         call('s', 'k', 'seal(credential)', 'sealed secret'),
                         db('add(connection)', 'DataConnection'),
                         db('record_audit(connection created)', 'audit entry')]))]),
                 choice('[import table]', 'import_dataset(project_id, body)', '_import_csv(connection, source)', [
                     db('saved_connection(connection_id)', 'connection'),
                     call('s', 'x', 'open_rows(source, max_rows)', 'rows or source error'),
                     alt(('[source unreachable or rejected]', []), ('[else: rows read]', [
                         db('add(dataset, version)', 'imported version')]))])]),
        data('Rename or Delete Dataset', 'IV 3.3.5', 'update_dataset(dataset_id, body)', [],
             participants={'f': ': FileStore'}, trigger='Rename or delete dataset', choices=[
                 choice('[rename]', 'update_dataset(dataset_id, body)', 'name_taken(project, name)', [
                     db('_get_dataset(dataset_id)', 'dataset'),
                     alt(('[archived or name taken]', []), ('[else: rename allowed]', [
                         db('record_audit(dataset renamed)', 'audit entry'),
                         db('flush()', 'name updated')]))]),
                 choice('[delete confirmed]', 'delete_dataset(dataset_id)', 'ensure_no_legal_hold(project)', [
                     db('_get_dataset(dataset_id)', 'dataset'),
                     alt(('[archived or legal hold]', []), ('[else: deletion allowed]', [
                         db('_remove_dataset(dataset)', 'dataset deleted'),
                         call('s', 'f', '_remove_files(keys)', 'files removed')]))])]),
        data('Upload New Dataset Version', 'IV 3.3.6', 'append_version(dataset, upload)',
             entry='add_dataset_version(dataset_id, file)', trigger='Upload new file for dataset', steps=[
            db('_get_dataset(dataset_id)', 'dataset'),
            call('s', 'f', 'receive_csv(file, target)', 'upload or validation error'),
            alt(('[invalid or archived]', []), ('[else: valid upload]', [
                db('add(version)', 'new version; approval pending if required')]))],
             participants={'f': ': FileStore'}, result='DatasetVersionItem'),
        data('Download or Preview Dataset Version', 'IV 3.3.7', 'read_rows(version)', [],
             participants={'f': ': FileStore'}, trigger='Preview or download version', choices=[
                 choice('[preview]', 'preview_dataset_version(dataset_id, version_id)', 'read_rows(version)', [
                     db('_get_version(version_id)', 'version'),
                     call('s', 'f', 'open(key)', 'rows'),
                     db('record_audit(dataset previewed)', 'audit entry')]),
                 choice('[download]', 'download_dataset_version(dataset_id, version_id)', 'attachment_headers(version)', [
                     db('_get_version(version_id)', 'version'),
                     db('record_audit(dataset downloaded)', 'audit entry'),
                     call('s', 'f', 'open(key)', 'file stream')])]),
        data('Browse and Preview Connection Source', 'IV 3.3.8', 'list_tables(schema)', [],
             participants={'x': ': SourceConnector'}, trigger='Browse or preview source', choices=[
                 choice('[browse]', 'list_tables(connection_id, schema)', 'reading(connection)', [
                     db('saved_connection(connection_id)', 'connection'),
                     call('s', 'x', 'list_tables(schema)', 'tables and files')]),
                 choice('[preview selected source]', 'preview_source(connection_id, body)', 'require_supported_source(source)', [
                     db('saved_connection(connection_id)', 'connection'),
                     alt(('[source not supported]', []), ('[else: supported]', [
                         call('s', 'x', 'open_rows(source, max_rows)', 'preview rows'),
                         db('record_audit(source previewed)', 'audit entry')]))])]),
        data('Rename Test or Delete Data Connection', 'IV 3.3.9', 'test_connection(connection_id)', [],
             participants={'x': ': SourceConnector'}, trigger='Rename, test or delete connection', choices=[
                 choice('[rename]', 'rename_connection(connection_id, body)', 'require_owner_or_manager(connection)', [
                     db('visible_connection(connection_id)', 'connection'),
                     alt(('[archived, not owner or name taken]', []), ('[else: rename allowed]', [
                         db('record_audit(connection renamed)', 'audit entry'),
                         db('flush()', 'name updated')]))]),
                 choice('[test]', 'test_connection(connection_id)', '_probe(connection)', [
                     db('visible_connection(connection_id)', 'connection'),
                     call('s', 'x', 'probe(secret)', 'test result'),
                     db('record_audit(connection tested)', 'audit entry')]),
                 choice('[delete confirmed]', 'delete_connection(connection_id)', 'require_owner_or_manager(connection)', [
                     db('visible_connection(connection_id)', 'connection'),
                     alt(('[archived or not owner]', []), ('[else: delete allowed]', [
                         db('delete(connection)', 'connection removed'),
                         db('record_audit(connection deleted)', 'audit entry')]))])]),
        data('Connect Google Sheets and Drive', 'IV 3.3.10', 'authorization_url(state)', [],
             participants={'g': ': GoogleOAuth', 'k': ': SecretBox'},
             trigger='Connect Google Sheets or Drive', choices=[
                 choice('[start]', 'google_connection_start(project_id)', 'authorization_url(state)', [
                     db('add(oauth_state)', 'state saved')]),
                 choice('[callback]', 'google_connection_callback(code, state)', 'exchange(code)', [
                     db('scalar(oauth_state)', 'state or none'),
                     alt(('[state invalid or consent denied]', []), ('[else: consent granted]', [
                         call('s', 'g', 'request_token(code)', 'token'),
                         call('s', 'k', 'seal(token)', 'sealed secret'),
                         db('update(connection)', 'Google connection saved')]))])]),
    ]),
    dict(folder='04-research-run-orchestration', slug='Research-Run-Orchestration',
         title='Research Run Orchestration', flows=[
        run('Start Research Run', 'IV 3.4.2', 'start_research_run(project, case, dataset_version)', [
            db('ensure_can_start_run(user_id)', 'eligibility'),
            alt(('[budget blocked or active run exists]', []), ('[start allowed]', [
                db('add(run)', 'run'),
                event('s', 'e', 'start_stage(run, stage, inputs)')]))],
             entry='create_run(project_id, body)', participants={'e': ': DatasetEngine'}, result='Run or start rejection', display='Show Run Studio or start error'),
        run('Monitor Run in Run Studio', 'IV 3.4.3', 'get_run(project_id, run_id)', entry='get_run_route(run_id)',
            trigger='Open run in Run Studio', steps=[
            db('get_run(project_id, run_id)', 'run with stages and recovery'),
            loop('[while authorized monitoring is open]', [
                {'from': 'w', 'to': 'c', 'label': 'stream_run_events(run_id, after)'},
                {'from': 'c', 'to': 's', 'label': 'event_generator(run, after)'},
                db('event_query(run, after)', 'new run events'),
                event('s', 'c', 'event_item(event)'),
                event('c', 'w', 'server-sent event')])],
            result='RunItem', display='Show latest run state'),
        flow('Answer Gate', 'IV 3.4.4', 'III 3.2.3.3; FR-28–30', 'Researcher',
             'DecisionController', 'DecisionService', 'answer_gate(engine_key, engine_run_id, gate_id, answer)', [
            db('get_run(project_id, run_id)', 'run'),
            alt(('[not eligible or gate no longer open]', []), ('[decision accepted]', [
                call('s', 't', 'answer_gate(engine_key, engine_run_id, gate_id, answer)', 'gate answered')]))],
             entry='answer_stage_gate(run_id, stage_run_id, gate_id, body)',
             participants={'t': ': StageEngine'}, trigger='Answer waiting item'),
        run('Accept Send Back or Rerun Stage', 'IV 3.4.5', 'accept_stage(stage_run, selection)', [],
            trigger='Accept, send back or rerun stage', choices=[
                choice('[accept]', 'accept(run_id, stage_run_id, body)', 'accept_stage(stage_run, selection)', [
                    db('get_run(project_id, run_id)', 'run'),
                    alt(('[checks or policy reject action]', []), ('[accept eligible version]', [
                        db('flush_consultations(run)', 'accepted stage')]))]),
                choice('[send back with reason]', 'send_back_stage(run_id, stage_run_id, body)', 'send_back(stage_run, target_stage_key, note)', [
                    db('get_run(project_id, run_id)', 'run'),
                    alt(('[version not reviewable]', []), ('[else: reviewable]', [
                        db('flush_consultations(run)', 'new draft stage')]))]),
                choice('[rerun]', 'rerun(run_id, stage_run_id, body)', 'rerun_stage(stage_run, reason)', [
                    db('ensure_within_budget(project_id)', 'budget check'),
                    alt(('[run ended or budget blocked]', []), ('[else: rerun allowed]', [
                        db('flush_consultations(run)', 'rerun scheduled')]))])]),
        # LOGOS UC-M06-04: cancel goes through Core confirmation; sync reconciles by command ID.
        run('Cancel and Synchronize Run', 'IV 3.4.6', 'stop_research_run(run)', [],
            participants={'k': ': StageEngine'}, trigger='Cancel or sync run', choices=[
            choice('[sync]', 'sync_run(run_id)', 'sync_stage_with_engine(stage_run)', [
                db('get_run(project_id, run_id)', 'run'),
                call('s', 'k', 'get_stage(engine_run_id)', 'engine state or lost'),
                alt(('[engine lost the stage]', [db('apply_run_status(run, failed)', 'run needs intervention')]),
                    ('[else: engine answered]', [db('apply_run_status(run, engine state)', 'run state updated')]))]),
            choice('[cancel]', 'stop_run(run_id)', 'stop_research_run(run)', [
                db('get_run(project_id, run_id)', 'run'),
                alt(('[run already ended]', []), ('[else: run active]', [
                    call('s', 'k', 'cancel(engine_run_id)', 'cancel accepted'),
                    db('append_run_event(run, stopped)', 'run stopped'),
                    db('record_audit(run stopped)', 'audit entry')]))])]),
        run('Raise Token Budget', 'IV 3.4.7', 'raise_run_budget(run, amount)', entry='raise_budget(run_id, body)',
            trigger='Raise run token budget', steps=[
            db('get_run(project_id, run_id)', 'run'),
            alt(('[archived or amount invalid]', []), ('[else: raise allowed]', [
                db('update(run token budget)', 'updated token budget'),
                db('record_audit(budget raised)', 'audit entry')]))],
            actor='Project Manager', result='RunItem'),
        run('View Review Rounds Diffs and Artifacts', 'IV 3.4.8', 'review_history(stage_run)',
            entry='list_reviews(run_id, stage_run_id)', trigger='Open review rounds', steps=[
            db('get_run(project_id, run_id)', 'run'),
            db('review_history(stage_run)', 'review rounds, findings and diffs')]),
        run('Comment On Run', 'IV 3.4.9', 'add(comment)', entry='create_comment(project_id, body)', trigger='Write comment', steps=[
            db('get_project_run(project_id, run_id)', 'run anchor'),
            alt(('[archived or anchor invalid]', []), ('[else: comment allowed]', [
                db('add(comment)', 'comment'),
                db('record_audit(comment created)', 'audit entry')]))],
            service='CommentService', repository='CommentRepository'),
        run('View Run List', 'IV 3.4.10', 'runs_of(workspace)', entry='list_runs(project_id)', trigger='Open run list', steps=[
            db('runs_of(workspace)', 'runs and current states')]),
        run('View Recovery State', 'IV 3.4.11', 'recovery_for(run)', entry='get_run_route(run_id)', trigger='Open recovery state', steps=[
            db('get_run(project_id, run_id)', 'run, stages and checks'),
            alt(('[repair within item budget]', [db('_stage_recovery(run, stage)', 'retrying details')]),
                ('[item share exhausted]', [db('_recovery(run, stage, awaiting)', 'human action required')]),
                ('[unrecoverable or missing model / key]', [db('_recovery(run, stage, failed)', 'failed technical reason')]))]),
        run('Download and Compare Artifacts', 'IV 3.4.12', 'download_run_artifact(run_id, artifact_id)', [],
            participants={'f': ': FileStore'}, trigger='List or download artifact', choices=[
                choice('[list versions]', 'list_run_artifacts(run_id)', 'get_run(project_id, run_id)', [
                    db('scalars(artifacts of run)', 'artifact versions')]),
                choice('[download]', 'download_run_artifact(run_id, artifact_id)', 'ensure_versions_allowed(artifact)', [
                    db('scalar(artifact)', 'artifact'),
                    db('record_audit(artifact downloaded)', 'audit entry'),
                    call('s', 'f', 'open(key)', 'file stream')])]),
        run('View Iteration Summary', 'IV 3.4.13', 'review_history(stage_run)', entry='list_reviews(run_id, stage_run_id)',
            trigger='Open iteration summary', steps=[
            db('review_history(stage_run)', 'iteration summary events')]),
        run('Edit or Delete Comment', 'IV 3.4.14', 'edit_comment(comment_id, body)', [], service='CommentService',
            repository='CommentRepository', trigger='Edit or delete own comment', choices=[
                choice('[edit]', 'edit_comment(comment_id, body)', '_live_comment(comment_id)', [
                    db('get(comment)', 'comment'),
                    alt(('[not author or project archived]', []), ('[else: author]', [db('flush()', 'updated comment')]))]),
                choice('[delete confirmed]', 'delete_comment(comment_id)', '_live_comment(comment_id)', [
                    db('get(comment)', 'comment'),
                    alt(('[not author or project archived]', []), ('[else: author]', [
                        db('record_audit(comment deleted)', 'audit entry'),
                        db('flush()', 'comment removed')]))])]),
        flow('Approve Additional Spending', 'IV 3.4.15',
             'Report7 (3) III 3.2.6; FR-88–93, FR-243–248; SR-03, SR-04', 'Project Manager',
             'RunController', 'BudgetService', 'ensure_within_budget(project_id)', [],
             participants={'t': ': RunOrchestrator', 'p': ': NotificationService'}, custom_tree=[
                 {'from': 't', 'to': 's', 'label': 'ensure_within_budget(project_id)'},
                 db('_usage(project_id)', 'month usage against budget'),
                 alt(('[budget limit reached]', [
                         db('add(spending_alert, limit)', 'alert'),
                         event('s', 'p', 'notify_project_members(project_id, kind)'),
                         {'from': 's', 'to': 't', 'label': 'over budget: run waits', 'reply': True}]),
                     ('[warning threshold reached]', [
                         db('add(spending_alert, warning)', 'alert'),
                         event('s', 'p', 'notify_project_members(project_id, kind)'),
                         {'from': 's', 'to': 't', 'label': 'continue with warning', 'reply': True}]),
                     ('[else: within budget]', [
                         {'from': 's', 'to': 't', 'label': 'continue', 'reply': True}])),
                 {'from': 'u', 'to': 'w', 'label': 'Raise budget or stop run'},
                 alt(('[raise budget]', [
                         {'from': 'w', 'to': 'c', 'label': 'raise_budget(run_id, body)'},
                         guarded('raise budget', [
                             {'from': 'c', 'to': 's', 'label': 'raise_run_budget(run, amount)'},
                             db('update(run token budget)', 'budget raised'),
                             event('s', 't', 'resume(run)'),
                             finish('RunItem', 'Show work resumed')])]),
                     ('[stop run]', [
                         {'from': 'w', 'to': 'c', 'label': 'stop_run(run_id)'},
                         guarded('stop run', [
                             {'from': 'c', 'to': 's', 'label': 'stop_research_run(run)'},
                             db('append_run_event(run, stopped)', 'run stopped'),
                             finish('RunItem', 'Show run stopped')])]))]),
        flow('Review and Approve a Release Manifest', 'IV 3.4.16',
             'Report7 (3) III 3.7; FR-94–96, FR-249–251; BR-62, BR-63, BR-79', 'Reviewer',
             'RunController', 'DossierService', 'vote(request, voter_user_id, outcome)', [],
             participants={'t': ': RunOrchestrator'}, custom_tree=[
                 {'from': 't', 'to': 's', 'label': 'request_approval(project_id, kind, subject_id)'},
                 db('package_now(run)', 'approval request'),
                 opt('[package or assets changed]', [
                     db('request_approval(project_id, kind, subject_id)', 'superseded version')]),
                 {'from': 's', 'to': 't', 'label': 'approval request', 'reply': True},
                 {'from': 'u', 'to': 'w', 'label': 'Open Release manifest and vote'},
                 {'from': 'w', 'to': 'c', 'label': 'vote_on_approval(approval_id, body)'},
                 guarded('vote on release', [
                     {'from': 'c', 'to': 's', 'label': 'vote(request, voter_user_id, outcome)'},
                     db('lock_request(project_id, request_id)', 'approval request'),
                     alt(('[self-approval not allowed or version superseded]',
                          finish('Approval rejected', 'Show MSG-52 or superseded notice')),
                         ('[approval policy satisfied]', [
                             db('flush()', 'approval'),
                             finish('Approval', 'Show Release manifest approved')]))])]),
        flow('Export a Research Dossier', 'IV 3.4.17',
             'Report7 (3) III 3.7; FR-97, FR-98; BR-64', 'Researcher',
             'RunController', 'PackageService', 'export_package(run, format)', [],
             custom_tree=[
                 {'from': 'u', 'to': 'w', 'label': 'Export package(format)'},
                 {'from': 'w', 'to': 'c', 'label': 'export_package(run_id, format)'},
                 guarded('export package', [
                     {'from': 'c', 'to': 's', 'label': '_built(run)'},
                     db('get_run(project_id, run_id)', 'run and built package'),
                     alt(('[package not built or not labelled]', finish('Export rejected', 'Show package not ready')),
                         ('[else: package ready]', [
                             {'from': 's', 'to': 's', 'label': 'report_md(), references_bib(), figure_files()'},
                             db('record_audit(package exported)', 'audit entry'),
                             finish('zip archive', 'Download package')]))])]),
        flow('Amend a Research Case', 'IV 3.4.18', 'III 3.2.3; UC-28; FR-17', 'Researcher',
             'RunController', 'ResearchCaseService', 'amend(run, change, reason)', entry='amend_case(run_id, body)', steps=[
            db('get_run(project_id, run_id)', 'run and case'),
            alt(('[archived, run active or reason missing]', []), ('[else: amend allowed]', [
                db('amend(case, change, reason)', 'amended case version'),
                db('append_run_event(run, case amended)', 'event appended')]))],
            repository='ResearchCaseRepository', trigger='Submit case change with reason',
            result='Case version', display='Show amended case or error'),
    ]),
]


def engine(title, slot, service, operation, steps, **kw):
    # Stages and the review loop are scheduled by the orchestrator (Start Research Run, FR-14,
    # FR-71), not started by a user click; the user only sees the published result.
    kw.setdefault('system_trigger', ': RunOrchestrator')
    kw.setdefault('display', 'Show stage result and pending decisions')
    return flow(title, slot, 'IV 3.5; FE-06–11; FR-37–78', 'Researcher',
                'RunController', service, operation, steps, **kw)


GROUPS += [
    dict(folder='05-research-engines', slug='Research-Engines', title='Research Engines', flows=[
        engine('Dataset Stage', 'IV 3.5.2', 'DatasetEngine', 'build(dataset_version)', [
            db('get(dataset_version)', 'pinned version'),
            call('s', 'h', 'profile(frame)', 'profile, dictionary and fitness'),
            call('s', 'q', 'confirm_role(columns)', 'gate opened'),
            alt(('[confirmation pending]', [db('save(stage waiting)', 'waiting for gate answer')]),
                ('[confirmed by user]', [
                    call('s', 'h', 'build_from_table(frame, roles)', 'snapshot with split'),
                    call('s', 'h', 'check(snapshot)', 'contract result'),
                    alt(('[contract red]', [db('save(repair tasks)', 'draft with checks red')]),
                        ('[contract green]', [call('s', 'r', 'verify(snapshot)', 'verified findings'),
                            db('add(artifact DatasetSnapshot)', 'snapshot for acceptance')]))]))],
               participants={'h': ': Harness', 'q': ': DecisionService', 'r': ': IndependentReviewService'}),
        engine('Hypothesis Stage', 'IV 3.5.3', 'HypothesisEngine', 'build_hypothesis_set(snapshot)', [
            db('get(artifact DatasetSnapshot)', 'snapshot'),
            call('s', 'l', 'search(query)', 'sources and source failures'),
            db('build_literature_base(cards)', 'LiteratureBase version'),
            db('build_hypotheses(literature, snapshot)', 'portfolio draft'),
            call('s', 'h', 'check_hypotheses(set)', 'check result'),
            alt(('[invalid hypothesis or weak baseline]', [db('save(repair need)', 'not accepted')]),
                ('[portfolio valid]', [call('s', 'q', 'check_selected_set(selection)', 'gate opened'),
                    alt(('[selection pending]', [db('save(stage waiting)', 'no automatic primary choice')]),
                        ('[user selected at least two and primary]', [db('add(artifact HypothesisSet)', 'selected portfolio')]))]))],
               participants={'l': ': ScholarlySource', 'h': ': Harness', 'q': ': DecisionService'}),
        engine('Experiment Design Stage', 'IV 3.5.4 / Figure IV-10',
               'ExperimentDesignEngine', 'build_analysis_plan(hypothesis_set)', [
            db('get(artifacts HypothesisSet, DatasetSnapshot)', 'accepted inputs'),
            db('build_exp_plan(hypotheses)', 'AnalysisPlan draft'),
            call('s', 'h', 'check_programs(plan)', 'program check result'),
            call('s', 'h', 'check_estimands(plan)', 'estimand checks'),
            alt(('[checks red]', [db('save(plan draft)', 'no lock written')]),
                ('[checks green]', [call('s', 'q', 'lock_options(plan)', 'lock gate opened'),
                    db('add(artifact AnalysisPlan)', 'plan waiting for user lock')]))],
               participants={'h': ': Harness', 'q': ': DecisionService'}),
        engine('Independent Review and Revision Rounds', 'IV 3.5.7',
               'IndependentReviewService', 'review_version(artifact)', [
            call('s', 'h', 'check(artifact)', 'contract status'),
            alt(('[contract red]', [db('save(repair tasks)', 'not ready for review')]),
                ('[contract green]', [
                    loop('[initial review, or confirmed blockers remain and revision round < 2]', [
                        {'kind': 'par', 'branches': [
                            ('[guard A: fresh isolated context]', call('s', 'g1', 'review_version(artifact)', 'anchored findings')),
                            ('[guard B: fresh isolated context]', call('s', 'g2', 'review_version(artifact)', 'anchored findings'))]},
                        call('s', 'h', 'verify(findings)', 'confirmed or rejected findings'),
                        alt(('[confirmed blockers and round available]', [
                            call('s', 'm', 'revise(artifact, findings)', 'repaired version'),
                            call('s', 'h', 'check(artifact)', 'new contract result')]),
                            ('[no confirmed blocker or round limit reached]', [db('save(review findings)', 'review outcome')]))]),
                    db('add(review record)', 'version ready for acceptance')]))],
               participants={'h': ': Harness', 'g1': 'guardA : ReviewerPersona', 'g2': 'guardB : ReviewerPersona', 'm': ': MakerPersona'}),
        engine('Execution Stage', 'IV 3.5.5 / Figure IV-10',
               'ExecutionEngine', 'run_confirm(lock)', [
            db('locked_plan(lock)', 'locked programs and split'),
            call('s', 'h', 'locked_programs(lock)', 'pipeline check'),
            alt(('[pipeline violates Lock]', [db('save(deviation request)', 'no silent change')]),
                ('[locked pipeline valid]', [
                    call('s', 'x', 'run_world(lock)', 'twin diagnostics'),
                    call('s', 'x', 'run_bench(lock)', 'dry-run diagnostics; no estimates'),
                    call('s', 'x', 'run_locked_tool(lock)', 'results stay hidden'),
                    call('s', 'h', 'locked_results(lock)', 'disclosure eligibility'),
                    alt(('[disclosure checks fail]', [db('save(rejection)', 'no estimates exposed')]),
                        ('[manual disclosure and user has not approved]', [db('save(stage waiting)', 'results remain hidden')]),
                        ('[checks pass and auto or user approved]', [
                            db('save(disclosed results)', 'disclosed results'),
                            call('s', 'h', 'build_records(results)', 'verdicts and claim ceiling'),
                            db('add(artifact EvidenceBundle)', 'EvidenceBundle version')]))]))],
               participants={'h': ': Harness', 'x': ': IsolatedExecutor'}),
        engine('Paper Stage', 'IV 3.5.6', 'PaperEngine', 'build_plan(evidence)', [
            db('get(accepted artifacts)', 'pinned inputs'),
            call('s', 'h', 'build_evidence(records)', 'tables and figures'),
            db('save(manuscript draft)', 'PaperPack draft'),
            call('s', 'h', 'verify_paper(pack)', 'claim and citation result'),
            alt(('[invalid claim or unresolved citation]', [db('save(repair tasks)', 'draft with checks red')]),
                ('[contract green]', [call('s', 'r', 'review_version(pack)', 'independent findings'),
                    db('add(artifact PaperPack)', 'PaperPack version')]))],
               participants={'h': ': Harness', 'r': ': IndependentReviewService'}),
        # 2026-11-03: user-facing Must use cases inside the stages (UC-38, UC-40, UC-43).
        flow('Build Literature Base', 'IV 3.5.8', 'III 3.4; UC-38; FR-43, FR-65; EX-04', 'Researcher',
             'RunController', 'HypothesisEngine', 'answer_gate(engine_run_id, gate_id, answer)', [],
             participants={'l': ': ScholarlySource'}, custom_tree=[
                 {'from': 'u', 'to': 'w', 'label': 'Search literature(query)'},
                 {'from': 'w', 'to': 'c', 'label': 'answer_stage_gate(run_id, stage_run_id, gate_id, body)'},
                 guarded('edit literature base', [
                     {'from': 'c', 'to': 's', 'label': 'answer_gate(engine_run_id, gate_id, answer)'},
                     call('s', 'l', 'search(query)', 'Metadata, abstracts and source failures'),
                     db('save(search log)', 'search log entry'),
                     alt(('[no eligible result]', finish('No eligible result', 'Show empty result and source failures')),
                         ('[else: results found]', [
                             db('build_pool(results)', 'screening list'),
                             finish('Screening list', 'Show studies to screen')]))]),
                 {'from': 'u', 'to': 'w', 'label': 'Include or exclude studies with reason'},
                 {'from': 'w', 'to': 'c', 'label': 'answer_stage_gate(run_id, stage_run_id, gate_id, body)'},
                 guarded('edit literature base', [
                     {'from': 'c', 'to': 's', 'label': 'screening(decisions)'},
                     db('build_literature_base(cards)', 'LiteratureBase version'),
                     finish('LiteratureBase version', 'Show updated Literature Base')])]),
        flow('Lock an Analysis Plan and Request a Deviation', 'IV 3.5.9',
             'III 3.5; UC-40; FR-48, FR-49, FR-56, FR-188, FR-189; LI-14', 'Researcher',
             'RunController', 'ExperimentDesignEngine', 'build_lock(plan)', [],
             participants={'t': ': RunOrchestrator', 'q': ': DecisionService'}, custom_tree=[
                 {'from': 'u', 'to': 'w', 'label': 'Lock AnalysisPlan'},
                 {'from': 'w', 'to': 'c', 'label': 'answer_stage_gate(run_id, stage_run_id, gate_id, body)'},
                 guarded('lock plan', [
                     {'from': 'c', 'to': 's', 'label': 'build_lock(plan)'},
                     db('check_lock(plan)', 'lock eligibility'),
                     alt(('[checks red or plan already locked]', finish('Lock rejected', 'Show lock error')),
                         ('[else: checks green and lock request pending]', [
                             db('add(artifact Lock)', 'immutable Lock'),
                             event('s', 't', 'apply_engine_event(stage_run, event)'),
                             finish('Lock', 'Show plan locked')]))]),
                 {'from': 'u', 'to': 'w', 'label': 'Request change to locked method with reason'},
                 {'from': 'w', 'to': 'c', 'label': 'answer_stage_gate(run_id, stage_run_id, gate_id, body)'},
                 guarded('request deviation', [
                     {'from': 'c', 'to': 's', 'label': 'deviate(lock, change, reason)'},
                     db('lock_of(plan)', 'Lock and change'),
                     alt(('[plan not locked or reason missing]', finish('Deviation rejected', 'Show deviation error')),
                         ('[else: valid deviation]', [
                             call('s', 'q', 'deviation_type(change)', 'deviation kind'),
                             db('save(deviation log)', 'deviation pending'),
                             finish('Deviation pending', 'Show deviation waiting for approval')]))])]),
        flow('Triage Exploration Candidates', 'IV 3.5.10',
             'III 3.6; UC-43; FR-57, FR-58, FR-59, FR-206, FR-207, FR-208', 'Researcher',
             'DecisionController', 'ExecutionEngine', 'answer_gate(engine_run_id, gate_id, answer)', [],
             participants={'t': ': RunOrchestrator', 'q': ': DecisionService'}, custom_tree=[
                 {'from': 't', 'to': 's', 'label': 'explore_run(plan)', 'async': True},
                 db('exploration_part(run)', 'exploration rows only'),
                 loop('[for each search procedure]', [
                     db('save(tried ledger)', 'ledger entry'),
                     opt('[result above current threshold]', [
                         call('s', 'q', 'explore_open(candidate)', 'candidate gate')])]),
                 {'from': 'u', 'to': 'w', 'label': 'Open candidate; confirm or reject'},
                 {'from': 'w', 'to': 'c', 'label': 'answer_stage_gate(run_id, stage_run_id, gate_id, body)'},
                 guarded('triage candidate', [
                     {'from': 'c', 'to': 's', 'label': 'answer_gate(engine_run_id, gate_id, answer)'},
                     db('get(gate)', 'candidate'),
                     alt(('[item no longer pending]', finish('Triage rejected', 'Show item already decided')),
                         ('[reject]', [
                             db('save(rejected candidate)', 'rejected candidate'),
                             finish('Candidate rejected', 'Show candidate rejected')]),
                         ('[confirm]', [
                             db('save(confirmed candidate)', 'candidate with tier'),
                             finish('Candidate confirmed', 'Show candidate with confirmation tier')]))])]),
    ]),
    dict(folder='06-ai-principal-investigator', slug='AI-Principal-Investigator',
         title='AI Principal Investigator', flows=[
        pi('View Lab Notebook', 'IV 3.6.5', 'get_run(project_id, run_id)', entry='notebook(run_id)',
           trigger='Open lab notebook', steps=[
            db('get_run(project_id, run_id)', 'run'),
            db('scalars(PiNote of run)', 'notes, proposals and assumptions')]),
        pi('View PI Overview and Close Report', 'IV 3.6.6', 'get_run(project_id, run_id)', entry='overview(run_id)',
           trigger='Open PI overview', steps=[
            db('get_run(project_id, run_id)', 'run progress'),
            db('scalars(PiConsultation of run)', 'consultations and decisions'),
            opt('[run ended]', [call('s', 'i', 'propose_next_step(run)', 'proposal from allowed set')])],
           participants={'i': ': AIPrincipalInvestigator'}),
        flow('Charter and Directives', 'IV 3.6.2', 'III 3.7.1; FR-31, FR-32', 'Researcher / Project Manager',
             'DecisionController', 'DecisionService', 'put_charter(run, charter, reason)', [],
             trigger='Submit charter or directive', choices=[
                 choice('[charter]', 'write_charter(run_id, body)', 'put_charter(run, charter, reason)', [
                     db('_writable_run(project_id, run_id)', 'run'),
                     alt(('[archived or not contributor]', []), ('[else: writable]', [
                         db('save(charter version)', 'charter recorded'),
                         db('flush_consultations(run)', 'consultations queued')]))]),
                 choice('[directive]', 'add_directive(run_id, body)', 'add(directive)', [
                     db('_writable_run(project_id, run_id)', 'run'),
                     alt(('[archived or not contributor]', []), ('[else: writable]', [
                         db('add(directive)', 'directive recorded'),
                         db('flush()', 'saved')]))])]),
        flow('Stage Outcome Failure and Close Consultations', 'IV 3.6.3', 'III 3.7.2; NS-03; FR-31, FR-35', 'Project member',
             'DecisionController', 'DecisionService', 'request_consultation(run, kind, stage_run)', [
                 db('open_consultation(run, kind, stage_run)', 'consultation'),
                 call('s', 'i', 'consult(request)', 'advice or failure'),
                 alt(('[consultation failed]', [db('flush()', 'failure recorded')]),
                     ('[advice returned]', [db('handle_result(consultation_id, result)', 'consultation result')]))],
             participants={'i': ': AIPrincipalInvestigator'}, system_trigger=': RunOrchestrator'),
        flow('Endorse or Retry Consultation', 'IV 3.6.4', 'III 3.7.3; FR-30, FR-177', 'Researcher / Project Manager',
             'DecisionController', 'DecisionService', 'endorse(consultation, answers)', [],
                 trigger='Endorse advice or ask again', choices=[
                     choice('[endorse advice]', 'endorse_consultation(run_id, consultation_id, body)', 'endorse(consultation, answers)', [
                         db('get(PiConsultation)', 'consultation'),
                         alt(('[not eligible or advice unavailable]', []), ('[else: eligible]', [
                             db('save(endorsement)', 'endorsement recorded'),
                             db('flush_consultations(run)', 'queued')]))]),
                     choice('[request new consultation]', 'retry_consultation(run_id, consultation_id)', 'retry(consultation_id)', [
                         db('get(PiConsultation)', 'consultation'),
                         db('ensure_within_budget(project_id)', 'budget check'),
                         alt(('[not eligible or budget blocked]', []), ('[else: eligible]', [
                             db('open_consultation(run, kind)', 'new consultation queued')]))])]),
    ]),
    dict(folder='07-notifications-integrations', slug='Notifications-Integrations',
         title='Notifications & Integrations', flows=[
        flow('Receive Notifications', 'IV 3.7.2', 'IV 3.7; FR-29, FR-100, FR-255, FR-264', 'Researcher',
             'CollaborationController', 'NotificationService', 'notify_project_members(project_id, kind)', [
                     db('effective_section(project, notifications)', 'project notification settings'),
                     db('add(notifications)', 'notification per recipient'),
                     event('s', 'p', 'notifications_changed(user_ids)'),
                     opt('[email enabled for kind]', [
                         call('s', 'i', 'send(to, subject, text, html)', 'delivery result')])],
             participants={'p': ': NotificationStream', 'i': ': EmailSender'},
             system_trigger='Project Event'),
        flow('View Decision Inbox', 'IV 3.7.6', 'IV 3.6; FR-28, FR-29; ADR-05', 'Researcher',
             'CollaborationController', 'InboxService', 'collect_inbox(user_id)', entry='read_inbox()',
             trigger='Open Decision Inbox', session_only=True, steps=[
                 db('collect_inbox(user_id)', 'open items of every kind, newest first')]),
        flow('Set Notification Preferences', 'IV 3.7.4', 'III 3.8.3; IV 3.7', 'Researcher',
             'CollaborationController', 'NotificationPreferenceService', 'patch_preferences(member, body)',
             entry='change_my_preferences(project_id, body)', trigger='Save notification groups', steps=[
                 db('require_member(project_id)', 'membership'),
                 alt(('[invalid groups]', []), ('[else: valid preferences]', [
                     db('save(preferences)', 'NotificationPreference')]))]),
        flow('Mark Notifications as Read', 'IV 3.7.5', 'III 3.8.4', 'Researcher',
             'CollaborationController', 'NotificationService', 'mark_read(notification_id)', [],
             session_only=True, trigger='Mark notifications as read', choices=[
                 choice('[one notice]', 'mark_read(notification_id)', '_mine(user_id)', [
                     db('execute(select notification)', 'notification or none'),
                     alt(('[not recipient]', []), ('[else: recipient]', [db('flush()', 'read state')]))]),
                 choice('[all own notices]', 'mark_all_read()', '_mine(user_id)', [
                     db('execute(update notifications)', 'own read states')])]),
        flow('View Reviewer Queue', 'IV 3.7.3', 'III 3.8.2; SC-13; FE-15', 'Project member',
             'CollaborationController', 'ReviewService', 'active_membership(user_id)', entry='my_assignments()',
             trigger='Open reviewer queue', steps=[
                 db('scalars(review assignments of user)', 'assignments'),
                 db('active_membership(user_id, project_id)', 'authorized items')], session_only=True,
             display='Show items awaiting the user review'),
    ]),
    dict(folder='08-administration-monitoring', slug='Administration-Monitoring',
         title='Administration & Monitoring', flows=[
        admin('Manage Users', 'IV 3.8.2', 'ensure_user_suspension(user)', entry='update_user_status(user_id, body)',
              trigger='Suspend or reactivate user', steps=[
            db('lock_user(user_id)', 'user'),
            alt(('[last Platform Admin or input invalid]', []), ('[else: permitted]', [
                db('update(user status)', 'updated user'), db('record_audit(user status changed)', 'audit entry')]))]),
        admin('Configure Models and Decision Provider', 'IV 3.8.3', 'put_model(role, body)', [],
              participants={'k': ': SecretBox', 'x': ': ModelProvider'}, trigger='Save or test model', choices=[
                  choice('[save model]', 'put_model(role, body)', 'seal(key)', [
                      call('s', 'k', 'seal(key)', 'sealed secret'),
                      db('save(ModelProfile)', 'ModelProfile'),
                      db('record_audit(model changed)', 'audit entry')]),
                  choice('[test model]', 'test_model(role, body)', 'probe_model(base_url, model, key)', [
                      db('credential(role)', 'sealed key'),
                      call('s', 'x', 'post(base_url, model)', 'capability result')])]),
        admin('Edit Platform and Engine Settings', 'IV 3.8.4', 'save_platform_settings(body, user_id)', [],
              trigger='Save platform or engine settings', choices=[
                  choice('[platform]', 'put_platform_settings(body)', 'save_platform_settings(body, user_id)', [
                      db('save(platform settings)', 'updated settings'),
                      db('record_audit(settings changed)', 'audit entry')]),
                  choice('[engine]', 'put_engine_settings(engine_key, body)', 'save_engine_overrides(engine_key, overrides)', [
                      alt(('[overrides invalid for engine schema]', []), ('[else: valid]', [
                          db('save(engine overrides)', 'updated overrides'),
                          db('record_audit(engine settings changed)', 'audit entry')]))])]),
        admin('View Usage Audit Log and Log Monitoring', 'IV 3.8.5', 'project_usage(filter)', [], actor='Tenant Admin / Platform Operator',
              service='MonitoringService', trigger='Open usage, audit log or logs', choices=[
                  choice('[usage]', 'project_usage(filter)', 'project_usage(filter)', [
                      db('execute(usage by project)', 'usage metrics')]),
                  choice('[audit log]', 'list_audit_events(filter)', 'audit_items(rows)', [
                      db('scalars(audit events)', 'audit entries')]),
                  choice('[service logs]', 'list_monitoring_events(filter)', 'event_filters(filter)', [
                      db('scalars(monitoring events)', 'log entries')])]),
        admin('View Admin Overview', 'IV 3.8.6', 'build_admin_overview(window)', actor='Platform Operator',
              entry='get_admin_overview(window)', trigger='Open admin overview', steps=[
            db('build_admin_overview(window)', 'usage, health and recent activity')],
              service='MonitoringService'),
        admin('View and Edit User Detail', 'IV 3.8.7', 'record_profile_update(user, display_name)', [],
              trigger='Open or edit user detail', choices=[
                  choice('[view]', 'list_users(query)', '_admin_item(user)', [
                      db('execute(users of tenant)', 'user detail without research content')]),
                  choice('[edit profile]', 'update_user_profile(user_id, body)', 'record_profile_update(user, display_name)', [
                      db('_tenant_user(user_id)', 'user'),
                      alt(('[input invalid]', []), ('[else: valid]', [
                          db('flush()', 'updated user')]))])]),
        admin('View All Projects', 'IV 3.8.8', 'project_usage(filter)', entry='project_usage(filter)', trigger='Open all projects', steps=[
            db('execute(projects with members, usage and runs)', 'metadata only')]),
        # LOGOS governance_change: a second Tenant Admin approves; the receipt is applied by M01.
        flow('Grant or Revoke Tenant Admin', 'IV 3.8.9', 'III 3.2.8.8; LOGOS M01, M05', 'Tenant Admin',
             'AdministrationController', 'IdentityService', 'set_member_role(tenant_id, user_id, body)',
             entry='set_member_role(tenant_id, user_id, body)', trigger='Grant or revoke Tenant Admin', steps=[
                 db('lock_user(user_id)', 'user and tenant membership'),
                 alt(('[not a member or last Tenant Admin]', []), ('[else: eligible]', [
                     db('add(role grant) or delete(role grant)', 'role changed'),
                     db('flush()', 'saved')]))]),
        admin('View System Health and Acknowledge Alerts', 'IV 3.8.10', 'acknowledge_monitoring_alert(alert_id)', [],
              actor='Platform Operator', service='MonitoringService',
              trigger='Open health or acknowledge alert', choices=[
                  choice('[view health]', 'get_admin_overview(window)', 'build_admin_overview(window)', [
                      db('build_admin_overview(window)', 'health and active alerts')]),
                  choice('[acknowledge alert]', 'acknowledge_monitoring_alert(alert_id)', '_alert_out(alert)', [
                      db('scalar(alert)', 'MonitoringAlert'),
                      alt(('[alert resolved or unknown]', []), ('[else: alert active]', [
                          db('record_audit(alert acknowledged)', 'audit entry'),
                          db('flush()', 'acknowledged alert')]))])]),
    ]),
]


def _slot_key(flow_def):
    number = re.match(r'IV 3\.(\d+)\.(\d+)', flow_def['slot'])
    return int(number.group(1)), int(number.group(2))


# Tabs and PNG numbers follow the report order (IV 3.x.y), so report figure n is tab n.
for _group in GROUPS:
    _group['flows'].sort(key=_slot_key)
