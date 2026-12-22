import unittest

import app


class AppTests(unittest.TestCase):
    def test_graph_is_compiled(self):
        self.assertIsNotNone(app.graph)

    def test_manager_reports_unconfigured_providers_without_losing_message(self):
        state = {"message": "test"}
        result = app.manager(state)
        self.assertEqual(result["message"], "test")
        self.assertIn("provider_error", result)


if __name__ == "__main__":
    unittest.main()
