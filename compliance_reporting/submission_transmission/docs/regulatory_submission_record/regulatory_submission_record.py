"""Doc runtime hooks for regulatory_submission_record."""

class DocRuntime:
    doc_key = "regulatory_submission_record"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'submit', 'retry', 'complete', 'escalate', 'archive']
