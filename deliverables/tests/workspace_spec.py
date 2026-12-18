"""Unit test sheets of the four Workspaces (Data, Question, Design, Execution) and their shared parts.

Each entry names the route function under test and the one test file that covers it; every test function of
that file becomes one UTCID (build_unit_test.py reads the file at build time), so the sheet always matches
the code of the run. Types N/A/B come from the test name. loc is the length of the function in the source.
"""

W = 'src/management/workspace/'
T = 'tests/integration/workspace/'


def _f(code, req, cls, file, desc, pre):
    return dict(code=code, req=req, pkg='management', dir='services/management', cls=cls, file=T + file + '.py',
                desc=desc, pre=pre)


WORKSPACE_FUNCTIONS = [
    _f('create_workspace', 'Create and open a Workspace', W + 'router.py', 'test_dataset_lifecycle',
       'Open a data Workspace from an intake or a published dataset version, with the dataset lifecycle around it.',
       'A project with an uploaded dataset; caller is a member'),
    _f('start_run', 'Start and finish a Workspace Run', W + 'runs_routes.py', 'test_workspace_runs',
       'Start, number and finish the Runs of a Workspace; one Run open at a time.',
       'A Workspace exists; caller is a Researcher of the project'),
    _f('send_turn', 'Answer an agent question or approve a change', W + 'router.py', 'test_workspace_hitl',
       'A turn of the Workspace agent: questions answered by the researcher, changes approved before they apply.',
       'An open Workspace session with a scripted model'),
    _f('decide_approvals', 'Answer an agent question or approve a change', W + 'router.py', 'test_workspace_decision_rights',
       'Decision rights of the researcher: a question is answered by choosing and is never handed to the system.',
       'An agent question is waiting for the researcher'),
    _f('read_phases', 'Workspace phases', W + 'phases_routes.py', 'test_workspace_phases',
       'The phases of a Workspace: where it stands and the move to the next phase.',
       'A Workspace with a scripted model'),
    _f('decide_seal', 'Diagnose data, approve cleaning and seal the holdout', W + 'data/routes.py', 'test_workspace_data',
       'A data Workspace checks, seals, cleans by reviewed steps and verifies a dataset version.',
       'A published dataset version of the project'),
    _f('tell_story', 'Understand and profile data', W + 'data/routes.py', 'test_workspace_eda',
       'The chart story of a data Workspace and the handoff built from it.',
       'A data Workspace with a checked dataset'),
    _f('declare_outcome', 'Seal the holdout', W + 'data/routes.py', 'test_workspace_integrity',
       'Integrity rules: each look at the outcome is recorded, and only a person opens the sealed holdout.',
       'A data Workspace with a sealed holdout'),
    _f('start_critic_review', 'Diagnose data and approve cleaning', W + 'data/routes.py', 'test_workspace_critic',
       'The independent critic: a blind analysis on its own model, compared with the assistant.',
       'A data Workspace with findings'),
    _f('pin_input', 'Request a Link', W + 'router.py', 'test_workspace_links',
       'Links between Workspaces: pinned inputs, stale marks and requests back up the chain.',
       'Two Workspaces of one study'),
    _f('choose_question', 'Frame the question and develop hypotheses', W + 'question/routes.py', 'test_workspace_question',
       'A question Workspace reads the data Workspace; a person proposes and chooses the question.',
       'A published data handoff'),
    _f('skill_entries', 'Build Literature Base from Search', W + 'skill_context.py', 'test_workspace_knowledge',
       'Knowledge of the agent: the Skill index and reading a Skill.',
       'A Workspace with published Skills'),
    _f('create_design', 'Create, review, dry run and lock the Protocol', W + 'design/routes.py', 'test_workspace_design',
       'A design Workspace: steps, reviews, dry run, submission and the locked Protocol.',
       'A chosen question and a published data handoff'),
    _f('start_runs', 'Run experiments from the locked Protocol', W + 'execution/routes.py', 'test_execution_workspace',
       'An Execution Workspace runs a locked design on a sealed table and reports the Result.',
       'A locked Protocol and a sealed table'),
    _f('read_cards', 'Download or compare artifacts', W + 'data/routes.py', 'test_workspace_deliverables',
       'Read what is handed over: cards, comparison of two revisions, the handoff and the notebook.',
       'A Workspace with finished work'),
    _f('spending_of', 'Warn on and enforce budgets', W + 'turns.py', 'test_workspace_spending',
       'A turn spends the project budget once; a project past its monthly ceiling is stopped.',
       'A project with a monthly budget'),
    _f('create_skill', 'Pin or upgrade a Skill', 'src/management/skills/router.py', 'test_skill_registry',
       'Create, publish and deprecate Skills; a published version never changes.',
       'Caller is a Platform Admin'),
    _f('update_workspace', 'Configure project settings', W + 'configuration_routes.py', 'test_configuration',
       'Configuration in three scopes: the nearest choice wins and every version is kept.',
       'A project with a Workspace'),
]
