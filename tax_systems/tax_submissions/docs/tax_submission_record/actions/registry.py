"""Action registry seed for tax_submission_record."""

from __future__ import annotations


DOC_ID = "tax_submission_record"
ALLOWED_ACTIONS = ['create', 'submit', 'retry', 'accept', 'reject', 'archive']
ACTION_RULES = {'create': {'allowed_in_states': ['draft', 'submitted', 'accepted', 'rejected', 'filed'], 'transitions_to': None}, 'submit': {'allowed_in_states': ['draft', 'submitted', 'accepted', 'rejected', 'filed'], 'transitions_to': 'submitted'}, 'retry': {'allowed_in_states': ['draft', 'submitted', 'accepted', 'rejected', 'filed'], 'transitions_to': None}, 'accept': {'allowed_in_states': ['draft', 'submitted', 'accepted', 'rejected', 'filed'], 'transitions_to': None}, 'reject': {'allowed_in_states': ['draft', 'submitted', 'accepted', 'rejected', 'filed'], 'transitions_to': 'rejected'}, 'archive': {'allowed_in_states': ['draft', 'submitted', 'accepted', 'rejected', 'filed'], 'transitions_to': 'archived'}}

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
