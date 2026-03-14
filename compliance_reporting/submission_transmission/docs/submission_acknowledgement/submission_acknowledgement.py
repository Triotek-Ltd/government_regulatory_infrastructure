"""Doc runtime hooks for submission_acknowledgement."""

class DocRuntime:
    doc_key = "submission_acknowledgement"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['record', 'link', 'archive']
