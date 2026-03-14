"""Doc runtime hooks for license_status_event."""

class DocRuntime:
    doc_key = "license_status_event"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['record', 'normalize', 'link', 'archive']
