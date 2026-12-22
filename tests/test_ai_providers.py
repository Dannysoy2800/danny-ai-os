import unittest

from ai_providers import AIProviderManager, ProviderError


class ProviderManagerTests(unittest.TestCase):
    def test_no_provider_is_configured_without_keys(self):
        manager = AIProviderManager(environ={})
        self.assertEqual(manager.configured_providers(), [])

    def test_configured_providers_follow_fallback_order(self):
        manager = AIProviderManager(environ={
            "GEMINI_API_KEY": "test-gemini",
            "GROQ_API_KEY": "test-groq",
            "AI_PROVIDER_ORDER": "groq,gemini",
        })
        self.assertEqual(manager.configured_providers(), ["groq", "gemini"])

    def test_default_provider_moves_to_front(self):
        manager = AIProviderManager(environ={
            "OPENAI_API_KEY": "test-openai",
            "GROQ_API_KEY": "test-groq",
            "AI_DEFAULT_PROVIDER": "openai",
            "AI_PROVIDER_ORDER": "groq,openai",
        })
        self.assertEqual(manager.configured_providers(), ["openai", "groq"])

    def test_status_does_not_expose_secret_values(self):
        manager = AIProviderManager(environ={"OPENAI_API_KEY": "super-secret"})
        status = manager.status()
        self.assertEqual(status["openai"], "configured")
        self.assertNotIn("super-secret", str(status))

    def test_empty_prompt_is_rejected(self):
        manager = AIProviderManager(environ={"OPENAI_API_KEY": "test"})
        with self.assertRaises(ValueError):
            manager.generate("   ")

    def test_generate_explains_missing_keys(self):
        manager = AIProviderManager(environ={})
        with self.assertRaisesRegex(ProviderError, "No AI provider is configured"):
            manager.generate("hello")


if __name__ == "__main__":
    unittest.main()
