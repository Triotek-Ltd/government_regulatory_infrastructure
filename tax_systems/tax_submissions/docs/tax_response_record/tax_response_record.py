"""Doc runtime hooks for tax_response_record."""

class DocRuntime:
    doc_key = "tax_response_record"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['record', 'normalize', 'link', 'archive']
