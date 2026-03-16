"""Action handler seed for customs_declaration_record:archive."""

from __future__ import annotations


DOC_ID = "customs_declaration_record"
ACTION_ID = "archive"
ACTION_RULE = {'allowed_in_states': ['draft', 'submitted', 'in_review', 'cleared', 'held', 'rejected'], 'transitions_to': 'archived'}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'relation_context': {'related_docs': ['clearance_status_event', 'customs_document_bundle', 'shipment_record', 'freight_booking'], 'borrowed_fields': ['shipment/cargo context from logistics docs', 'authority context from customs profile setup'], 'inferred_roles': ['operations coordinator']}, 'actors': ['operations coordinator'], 'action_actors': {'create': ['operations coordinator'], 'submit': ['operations coordinator'], 'update': ['operations coordinator'], 'reject': ['operations coordinator'], 'archive': ['operations coordinator']}}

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
