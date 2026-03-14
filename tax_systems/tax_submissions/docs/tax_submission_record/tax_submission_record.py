"""Doc runtime hooks for tax_submission_record."""

class DocRuntime:
    doc_key = "tax_submission_record"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'submit', 'retry', 'accept', 'reject', 'archive']
