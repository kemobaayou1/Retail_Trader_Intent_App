import unittest
from pathlib import Path
from streamlit.testing.v1 import AppTest

class InterfaceTests(unittest.TestCase):
    def test_session_flow(self):
        app=AppTest.from_file(str(Path(__file__).resolve().parents[1] / 'streamlit_app.py')).run(timeout=30)
        self.assertEqual(len(app.exception),0)
        app.button[0].click().run()
        self.assertEqual(len(app.error),1)
        app.button[2].click().run()
        self.assertIn('buying another',app.text_area[0].value)
        app.button[0].click().run()
        self.assertEqual(len(app.exception),0)
        self.assertIsNotNone(app.session_state.prediction)
        app.button[1].click().run()
        self.assertEqual(app.text_area[0].value,'')
        self.assertIsNone(app.session_state.prediction)

if __name__=='__main__':unittest.main()
