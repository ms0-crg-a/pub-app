import importlib
import json
import os
from pathlib import Path
import sqlite3
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch


class ReportTests(unittest.TestCase):
    def test_find_user_treats_names_as_values(self):
        from src.report_g4r import find_user

        with sqlite3.connect(":memory:") as db:
            db.execute("CREATE TABLE users (name TEXT)")
            db.executemany("INSERT INTO users VALUES (?)", [("Alice",), ("O'Reilly",)])
            for name, expected in [
                ("Alice", [("Alice",)]),
                ("O'Reilly", [("O'Reilly",)]),
                ("' OR 1=1 --", []),
            ]:
                with self.subTest(name=name):
                    self.assertEqual(find_user(db, SimpleNamespace(args={"name": name})), expected)

    def test_titles_are_passed_as_one_literal_argument(self):
        modules = ("g4r", "p2a", "p2b", "q2a", "q2b", "q2e")
        with tempfile.TemporaryDirectory() as directory:
            executable = Path(directory) / "report"
            executable.write_text(
                f"#!{sys.executable}\nimport json, sys\nprint(json.dumps(sys.argv[1:]))\n"
            )
            executable.chmod(0o755)
            with patch.dict(os.environ, {"PATH": directory + os.pathsep + os.environ.get("PATH", "")}):
                for module in modules:
                    run_report = importlib.import_module(f"src.report_{module}").run_report
                    for title in ("Quarterly Report", "Quarterly; printf INJECTED"):
                        with self.subTest(module=module, title=title):
                            output = run_report(SimpleNamespace(args={"title": title}))
                            self.assertEqual(json.loads(output), ["--title", title])


if __name__ == "__main__":
    unittest.main()
