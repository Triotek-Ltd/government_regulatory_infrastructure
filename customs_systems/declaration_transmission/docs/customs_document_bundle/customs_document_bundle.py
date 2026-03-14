"""Doc runtime hooks for customs_document_bundle."""

class DocRuntime:
    doc_key = "customs_document_bundle"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'complete', 'submit', 'update', 'archive']
