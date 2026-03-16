"""Action handler seed for tax_integration_profile:archive."""

from __future__ import annotations


DOC_ID = "tax_integration_profile"
ACTION_ID = "archive"
ACTION_RULE = {'allowed_in_states': ['draft', 'verified', 'active'], 'transitions_to': 'archived'}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'relation_context': {'related_docs': ['tax_submission_record', 'tax_response_record'], 'borrowed_fields': ['taxpayer/authority context from compliance or finance setup where linked'], 'inferred_roles': ['compliance officer']}, 'actors': ['compliance officer'], 'action_actors': {'create': ['compliance officer'], 'verify': ['compliance officer'], 'activate': ['compliance officer'], 'archive': ['compliance officer']}}

def handle_archive(payload: dict, context: dict | None = None) -> dict:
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
