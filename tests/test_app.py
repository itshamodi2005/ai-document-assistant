import unittest
from pathlib import Path
from unittest.mock import patch
from streamlit.testing.v1 import AppTest

class AppSmokeTest(unittest.TestCase):
    def test_demo_evidence(self):
        with patch.dict("os.environ", {"ENABLE_LOCAL_LLM": "0"}):
            app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app.py"), default_timeout=30).run()
            self.assertEqual(len(app.exception), 0)
            self.assertEqual(app.metric[0].value, "3")
            app.button[0].click().run()
            self.assertEqual(len(app.exception), 0)
            self.assertTrue(any("25 annual leave days" in item.value for item in app.text))
            app.text_input[0].set_value("xyzzy").run()
            app.button[0].click().run()
            self.assertEqual(len(app.exception), 0)
            self.assertTrue(any("No relevant" in item.value for item in app.info))
