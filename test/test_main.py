import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from main import main


class HelloWorldTests(unittest.TestCase):
    def test_main_prints_hello_world(self):
        output = io.StringIO()

        with redirect_stdout(output):
            main()

        self.assertEqual(
            output.getvalue(),
            "Hello, World!\nHello, World3!\n",
        )

    def test_main_returns_none(self):
        output = io.StringIO()

        with redirect_stdout(output):
            result = main()

        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
