import io
import runpy
import unittest
from contextlib import redirect_stdout
from pathlib import Path


class AppTest(unittest.TestCase):
    def test_prints_hello_world(self):
        output = io.StringIO()

        with redirect_stdout(output):
            runpy.run_path(str(Path(__file__).with_name("app.py")))

        self.assertEqual(output.getvalue(), "Hello, world!\n")


if __name__ == "__main__":
    unittest.main()
