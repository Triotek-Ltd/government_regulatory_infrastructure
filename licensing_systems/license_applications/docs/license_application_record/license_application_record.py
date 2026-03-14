"""Doc runtime hooks for license_application_record."""

class DocRuntime:
    doc_key = "license_application_record"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'submit', 'update', 'approve', 'reject', 'archive']
