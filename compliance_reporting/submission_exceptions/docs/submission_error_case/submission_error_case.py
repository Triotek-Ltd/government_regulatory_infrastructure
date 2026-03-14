"""Doc runtime hooks for submission_error_case."""

class DocRuntime:
    doc_key = "submission_error_case"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'assign', 'investigate', 'correct', 'retry', 'close', 'archive']
