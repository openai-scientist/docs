"""Tables of each data module, in the order of Report 7 sections IV 2.2.1 to 2.2.12.

build_db_diagram.py draws one figure per module from this map; a table referenced from another
module is drawn as a grey key-only table, so every line still ends on a table.
"""
GROUPS = {
    'Identity-and-Access': ['tenants', 'tenant_memberships', 'users', 'user_platform_roles', 'auth_sessions',
                            'email_otps', 'google_connection_grants'],
    'Project-and-Team': ['projects', 'project_memberships', 'project_files', 'document_classifications',
                         'project_records', 'comments', 'text_translations', 'project_explore_sessions',
                         'project_explore_steps', 'conflict_declarations'],
    'Research-Workspace': ['workspaces', 'workspace_inputs', 'workspace_exploration_threads',
                           'workspace_exploration_steps', 'study_records', 'agent_sessions', 'agent_memory_sessions',
                           'agent_memory_items', 'skills', 'skill_versions', 'skill_version_phases',
                           'workspace_skill_pins', 'exploration_notes', 'research_contexts', 'paper_profiles',
                           'paper_index', 'paper_evidence'],
    'Research-Data': ['datasets', 'dataset_versions', 'dataset_version_resources', 'dataset_classifications',
                      'dataset_column_classifications', 'data_use_grants', 'data_connections'],
    'Decisions-and-Approvals': ['approval_policies', 'approval_requests', 'approval_votes', 'authority_receipts',
                                'review_assignments', 'stage_decisions', 'run_gates', 'pi_consultations', 'pi_notes'],
    'Run-Orchestration': ['research_runs', 'stage_runs', 'run_events', 'run_artifacts', 'engine_commands', 'runners',
                          'runner_jobs', 'cloud_worker_seen', 'research_seals', 'research_envelope_entries',
                          'research_envelope_unseals', 'writing_document_versions', 'writing_bank_journals',
                          'writing_bank_contexts'],
    'Results-and-Release': ['release_manifests', 'share_grants'],
    'Configuration-and-Policy': ['config_versions', 'config_snapshots'],
    'Providers-and-Credentials': ['model_profiles', 'credential_versions', 'integration_secrets', 'model_leases'],
    'Resources-and-Budget': ['budget_accounts', 'budget_allocations', 'budget_holds', 'cost_entries',
                             'cost_ledger_start', 'spending_alerts'],
    'Notifications': ['notifications', 'notification_preferences', 'notification_emails'],
    'Audit-and-Operations': ['audit_events', 'audit_chain_heads', 'audit_checkpoints', 'incidents', 'legal_holds',
                             'pending_purges', 'domain_events', 'domain_event_cursors', 'monitoring_events',
                             'monitoring_alerts', 'monitoring_capture_gaps', 'monitoring_worker_states'],
}

# report section of each module, used for figure captions and ERD group notes
TITLES = {
    'Identity-and-Access': '2.2.1 Identity and Access',
    'Project-and-Team': '2.2.2 Project and Team',
    'Research-Workspace': '2.2.3 Research Workspace',
    'Research-Data': '2.2.4 Research Data',
    'Decisions-and-Approvals': '2.2.5 Decisions and Approvals',
    'Run-Orchestration': '2.2.6 Run Orchestration',
    'Results-and-Release': '2.2.7 Results and Release',
    'Configuration-and-Policy': '2.2.8 Configuration and Policy',
    'Providers-and-Credentials': '2.2.9 Providers and Credentials',
    'Resources-and-Budget': '2.2.10 Resources and Budget',
    'Notifications': '2.2.11 Notifications',
    'Audit-and-Operations': '2.2.12 Audit and Operations',
}

# Report figures: modules that reference each other heavily share one figure; a module with no
# relationship (Configuration and Policy) has no figure. Value: (caption title, modules, section heading it sits under)
FIGURES = {
    'Identity-Projects-and-Teams': ('Identity, Projects and Teams', ['Identity-and-Access', 'Project-and-Team']),
    'Research-Workspace': ('Research Workspace', ['Research-Workspace']),
    'Research-Data-and-Release': ('Research Data and Release', ['Research-Data', 'Results-and-Release']),
    'Runs-and-Decisions': ('Runs and Decisions', ['Decisions-and-Approvals', 'Run-Orchestration']),
    'Platform-Operations': ('Platform Operations', ['Providers-and-Credentials', 'Resources-and-Budget',
                                                    'Notifications', 'Audit-and-Operations']),
}
