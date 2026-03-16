"""Action handler seed for regulatory_submission_record:escalate."""

from __future__ import annotations


DOC_ID = "regulatory_submission_record"
ACTION_ID = "escalate"
ACTION_RULE = {'allowed_in_states': ['draft', 'submitted', 'acknowledged', 'rejected', 'completed', 'escalated'], 'transitions_to': 'escalated'}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'relation_context': {'related_docs': ['submission_acknowledgement', 'submission_error_case', 'regulatory_filing'], 'borrowed_fields': ['authority/program context from compliance or ecosystem filing docs'], 'inferred_roles': ['compliance officer', 'case owner']}, 'actors': ['compliance officer', 'case owner'], 'action_actors': {'create': ['compliance officer'], 'submit': ['compliance officer'], 'archive': ['case owner']}}

def handle_escalate(payload: dict, context: dict | None = None) -> dict:
    context = context or {}
    next_state = ACTION_RULE.get("transitions_to")
    updates = {STATE_FIELD: next_state} if STATE_FIELD and next_state else {}
    return {
        "doc_id": DOC_ID,
        "action_id": ACTION_ID,
        "payload": payload,
        "context": context,
        "allowed_in_states": ACTION_RULE.get("allowed_in_states", []),
        "next_state": next_state,
        "updates": updates,
        "workflow_objective": WORKFLOW_HINTS.get("business_objective"),
    }
