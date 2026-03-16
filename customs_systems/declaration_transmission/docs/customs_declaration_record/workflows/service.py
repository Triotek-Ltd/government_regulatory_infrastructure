"""Workflow service seed for customs_declaration_record."""

from __future__ import annotations


DOC_ID = "customs_declaration_record"
ARCHETYPE = "transaction"
INITIAL_STATE = 'draft'
STATES = ['draft', 'submitted', 'in_review', 'cleared', 'held', 'rejected', 'archived']
TERMINAL_STATES = ['archived']
ACTION_RULES = {'create': {'allowed_in_states': ['draft', 'submitted', 'in_review', 'cleared', 'held', 'rejected'], 'transitions_to': None}, 'submit': {'allowed_in_states': ['draft', 'submitted', 'in_review', 'cleared', 'held', 'rejected'], 'transitions_to': 'submitted'}, 'update': {'allowed_in_states': ['draft', 'submitted', 'in_review', 'cleared', 'held', 'rejected'], 'transitions_to': None}, 'clear': {'allowed_in_states': ['draft', 'submitted', 'in_review', 'cleared', 'held', 'rejected'], 'transitions_to': None}, 'hold': {'allowed_in_states': ['draft', 'submitted', 'in_review', 'cleared', 'held', 'rejected'], 'transitions_to': None}, 'reject': {'allowed_in_states': ['draft', 'submitted', 'in_review', 'cleared', 'held', 'rejected'], 'transitions_to': 'rejected'}, 'archive': {'allowed_in_states': ['draft', 'submitted', 'in_review', 'cleared', 'held', 'rejected'], 'transitions_to': 'archived'}}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'relation_context': {'related_docs': ['clearance_status_event', 'customs_document_bundle', 'shipment_record', 'freight_booking'], 'borrowed_fields': ['shipment/cargo context from logistics docs', 'authority context from customs profile setup'], 'inferred_roles': ['operations coordinator']}, 'actors': ['operations coordinator'], 'action_actors': {'create': ['operations coordinator'], 'submit': ['operations coordinator'], 'update': ['operations coordinator'], 'reject': ['operations coordinator'], 'archive': ['operations coordinator']}}

class WorkflowService:
    def allowed_actions_for_state(self, state: str | None) -> list[str]:
        if not state:
            return list(ACTION_RULES.keys())
        allowed = []
        for action_id, rule in ACTION_RULES.items():
            states = rule.get("allowed_in_states") or []
            if not states or state in states:
                allowed.append(action_id)
        return allowed

    def is_action_allowed(self, action_id: str, state: str | None) -> bool:
        return action_id in self.allowed_actions_for_state(state)

    def next_state_for(self, action_id: str) -> str | None:
        rule = ACTION_RULES.get(action_id, {})
        return rule.get("transitions_to")

    def apply_action(self, action_id: str, state: str | None) -> dict:
        if not self.is_action_allowed(action_id, state):
            raise ValueError(f"Action '{action_id}' is not allowed in state '{state}'")
        next_state = self.next_state_for(action_id)
        updates = {STATE_FIELD: next_state} if STATE_FIELD and next_state else {}
        return {
            "action_id": action_id,
            "current_state": state,
            "next_state": next_state,
            "updates": updates,
        }

    def is_terminal(self, state: str | None) -> bool:
        return bool(state and state in TERMINAL_STATES)

    def workflow_summary(self) -> dict:
        return {
            "initial_state": INITIAL_STATE,
            "states": STATES,
            "terminal_states": TERMINAL_STATES,
            "business_objective": WORKFLOW_HINTS.get("business_objective"),
            "ordered_steps": WORKFLOW_HINTS.get("ordered_steps", []),
        }

    def workflow_profile(self) -> dict:
        return {'mode': 'transaction_flow', 'supports_submission': True}
