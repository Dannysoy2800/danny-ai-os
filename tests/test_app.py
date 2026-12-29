import unittest

import app


class AppTests(unittest.TestCase):
    def test_graph_is_compiled(self):
        self.assertIsNotNone(app.graph)

    def test_manager_preserves_state(self):
        state = {"message": "test"}
        self.assertEqual(app.manager(state), state)

    def test_graph_returns_invoked_message(self):
        result = app.graph.invoke({"message": "Build a useful AI tool"})
        self.assertEqual(result["message"], "Build a useful AI tool")


if __name__ == "__main__":
    unittest.main()
