import unittest

from zunmera_whatsapp_config import (
    WhatsAppConfigurationError,
    is_public_https_callback_url,
    validate_whatsapp_webhook_configuration,
    validate_whatsapp_outbound_configuration,
)


def valid_environment():
    return {
        "ZUNMERA_WHATSAPP_WEBHOOK_ENABLED": "true",
        "ZUNMERA_WHATSAPP_WEBHOOK_URL":
            "https://staging.zunmera.example/webhooks/whatsapp",
        "META_APP_ID": "123456789012345",
        "META_APP_SECRET": "test-app-secret-not-a-real-secret",
        "META_WHATSAPP_BUSINESS_ACCOUNT_ID": "123456789012345",
        "META_WHATSAPP_PHONE_NUMBER_ID": "123456789012345",
        "META_WHATSAPP_VERIFY_TOKEN": "test-verify-token",
    }


class WhatsAppConfigurationTests(unittest.TestCase):

    def test_valid_configuration(self):
        self.assertTrue(validate_whatsapp_webhook_configuration(
            valid_environment()
        ))

    def test_callback_must_be_public_https_exact_endpoint(self):
        valid = "https://staging.zunmera.example/webhooks/whatsapp"
        self.assertTrue(is_public_https_callback_url(valid))
        for candidate in (
            "http://staging.zunmera.example/webhooks/whatsapp",
            "https://localhost/webhooks/whatsapp",
            "https://127.0.0.1/webhooks/whatsapp",
            "https://staging.zunmera.example/other",
            "https://staging.zunmera.example/webhooks/whatsapp?debug=1",
            "https://user:pass@staging.zunmera.example/webhooks/whatsapp",
            "https://staging.zunmera.example:444/webhooks/whatsapp",
        ):
            with self.subTest(candidate=candidate):
                self.assertFalse(is_public_https_callback_url(candidate))

    def test_missing_values_fail_without_disclosing_secret(self):
        environment = valid_environment()
        secret = environment.pop("META_APP_SECRET")
        with self.assertRaises(WhatsAppConfigurationError) as raised:
            validate_whatsapp_webhook_configuration(environment)
        self.assertIn("META_APP_SECRET", str(raised.exception))
        self.assertNotIn(secret, str(raised.exception))

    def test_non_numeric_account_identifiers_fail_closed(self):
        environment = valid_environment()
        environment["META_WHATSAPP_PHONE_NUMBER_ID"] = "phone-number"
        with self.assertRaisesRegex(
            WhatsAppConfigurationError, "identifiers must be numeric"
        ):
            validate_whatsapp_webhook_configuration(environment)

    def test_disabled_flag_fails_closed(self):
        environment = valid_environment()
        environment["ZUNMERA_WHATSAPP_WEBHOOK_ENABLED"] = "false"
        with self.assertRaisesRegex(
            WhatsAppConfigurationError, "not enabled"
        ):
            validate_whatsapp_webhook_configuration(environment)

    def test_outbound_requires_explicit_flag_token_and_version(self):
        environment = valid_environment()
        with self.assertRaisesRegex(
            WhatsAppConfigurationError, "outbound messaging is not enabled"
        ):
            validate_whatsapp_outbound_configuration(environment)
        environment["ZUNMERA_WHATSAPP_OUTBOUND_ENABLED"] = "true"
        environment["META_WHATSAPP_ACCESS_TOKEN"] = "test-token"
        environment["META_WHATSAPP_GRAPH_API_VERSION"] = "v20.0"
        self.assertTrue(validate_whatsapp_outbound_configuration(environment))


if __name__ == "__main__":
    unittest.main()
