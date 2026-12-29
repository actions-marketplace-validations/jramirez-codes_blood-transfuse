import contextlib
import io
import unittest

import upgrade


class CliTest(unittest.TestCase):
    def test_version(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), self.assertRaises(SystemExit) as stop:
            upgrade.main(["--version"])
        self.assertEqual(stop.exception.code, 0)
        self.assertIn(upgrade.__version__, out.getvalue())


if __name__ == "__main__":
    unittest.main()
