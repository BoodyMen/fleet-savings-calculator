import unittest

from hubspot import build_hubspot_payload


class HubSpotPayloadTests(unittest.TestCase):
    def test_builds_expected_payload_with_context(self):
        payload = build_hubspot_payload(
            portal_id="123456",
            form_guid="abcdef",
            data={
                "name": "Ada Lovelace",
                "email": "ada@example.com",
                "company": "Powerdot",
                "country": "Portugal",
                "fleet_size": "500",
                "consumption": "300",
            },
            page_name="Fleet Simulator",
            page_uri="https://example.com",
        )

        self.assertEqual(payload["portalId"], "123456")
        self.assertEqual(payload["formGuid"], "abcdef")
        self.assertEqual(payload["fields"][0]["name"], "name")
        self.assertEqual(payload["fields"][0]["value"], "Ada Lovelace")
        self.assertEqual(payload["fields"][1]["name"], "email")
        self.assertEqual(payload["fields"][2]["name"], "company")
        self.assertEqual(payload["context"]["pageName"], "Fleet Simulator")
        self.assertEqual(payload["context"]["pageUri"], "https://example.com")


if __name__ == "__main__":
    unittest.main()
