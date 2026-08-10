"""Helpers for HubSpot form configuration and payload building."""


def build_hubspot_payload(portal_id, form_guid, data, page_name=None, page_uri=None):
    """Build a payload that can be posted to HubSpot's form endpoint."""
    return {
        "portalId": str(portal_id),
        "formGuid": str(form_guid),
        "fields": [
            {"name": key, "value": value}
            for key, value in data.items()
        ],
        "context": {
            "pageName": page_name or "Fleet Simulator",
            "pageUri": page_uri or "",
        },
    }


def get_hubspot_form_config(lang):
    """Return the HubSpot form configuration for the current language."""
    forms = {
        "en": {
            "region": "na1",
            "portal_id": "5796726",
            "form_id": "082201d8-fa11-442c-b652-9386f5d62a62",
        },
        "pt": {
            "region": "na1",
            "portal_id": "5796726",
            "form_id": "3274cc51-1c7d-45c1-bdd0-a40a21bed3f4",
        },
        "fr": {
            "region": "na1",
            "portal_id": "5796726",
            "form_id": "dae77aa1-0b69-4392-badd-7832f962c2cf",
        },
        "es": {
            "region": "na1",
            "portal_id": "5796726",
            "form_id": "37c65195-a87f-4377-a953-925f37cba645",
        },
    }
    return forms.get(lang, forms["en"])
