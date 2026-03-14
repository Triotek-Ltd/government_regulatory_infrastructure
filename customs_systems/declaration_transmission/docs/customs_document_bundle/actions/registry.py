"""Action registry seed for customs_document_bundle."""

from __future__ import annotations


DOC_ID = "customs_document_bundle"
ALLOWED_ACTIONS = ['create', 'complete', 'submit', 'update', 'archive']
ACTION_RULES = {'create': {'allowed_in_states': ['draft', 'ready', 'submitted'], 'transitions_to': None}, 'complete': {'allowed_in_states': ['draft', 'ready', 'submitted'], 'transitions_to': None}, 'submit': {'allowed_in_states': ['draft', 'ready', 'submitted'], 'transitions_to': 'submitted'}, 'update': {'allowed_in_states': ['draft', 'ready', 'submitted'], 'transitions_to': None}, 'archive': {'allowed_in_states': ['draft', 'ready', 'submitted'], 'transitions_to': 'archived'}}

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
