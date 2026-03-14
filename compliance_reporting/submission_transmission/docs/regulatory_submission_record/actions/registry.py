"""Action registry seed for regulatory_submission_record."""

from __future__ import annotations


DOC_ID = "regulatory_submission_record"
ALLOWED_ACTIONS = ['create', 'submit', 'retry', 'complete', 'escalate', 'archive']
ACTION_RULES = {'create': {'allowed_in_states': ['draft', 'submitted', 'acknowledged', 'rejected', 'completed', 'escalated'], 'transitions_to': None}, 'submit': {'allowed_in_states': ['draft', 'submitted', 'acknowledged', 'rejected', 'completed', 'escalated'], 'transitions_to': 'submitted'}, 'retry': {'allowed_in_states': ['draft', 'submitted', 'acknowledged', 'rejected', 'completed', 'escalated'], 'transitions_to': None}, 'complete': {'allowed_in_states': ['draft', 'submitted', 'acknowledged', 'rejected', 'completed', 'escalated'], 'transitions_to': None}, 'escalate': {'allowed_in_states': ['draft', 'submitted', 'acknowledged', 'rejected', 'completed', 'escalated'], 'transitions_to': 'escalated'}, 'archive': {'allowed_in_states': ['draft', 'submitted', 'acknowledged', 'rejected', 'completed', 'escalated'], 'transitions_to': 'archived'}}

STATE_FIELD = 'workflow_state'

def get_action_handler_name(action_id: str) -> str:
    return f"handle_{action_id}"

def get_action_module_path(action_id: str) -> str:
    return f"actions/{action_id}.py"

def action_contract(action_id: str) -> dict:
    return {
        "state_field": STATE_FIELD,
        "rule": ACTION_RULES.get(action_id, {}),
    }
