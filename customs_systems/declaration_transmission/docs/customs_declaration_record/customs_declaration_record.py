"""Doc runtime hooks for customs_declaration_record."""

class DocRuntime:
    doc_key = "customs_declaration_record"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'submit', 'update', 'clear', 'hold', 'reject', 'archive']
