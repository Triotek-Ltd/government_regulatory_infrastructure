"""Doc runtime hooks for license_integration_profile."""

class DocRuntime:
    doc_key = "license_integration_profile"

    def validate(self, payload):
        return payload

    def allowed_actions(self):
        return ['create', 'verify', 'activate', 'disable', 'archive']
