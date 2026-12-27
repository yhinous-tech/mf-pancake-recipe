import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

EXPECTED_LINE = "Whisk 1c flour, 1 tbsp sugar, 1 tsp baking powder, 1/2 tsp salt with 1c buttermilk, 1 yolk, 2 tbsp melted butter; fold in 1 whipped egg white, rest 10 min, cook 1/4c on medium, flip on bubbles, 2 min."
EXPECTED_OUTPUT = (EXPECTED_LINE + "\n").encode("utf-8")
MAIN_PY = Path(__file__).resolve().parents[1] / "main.py"


def run_main(output_dir, *args):
    env = os.environ.copy()
    env["MAKEFUN_OUTPUT_DIR"] = str(output_dir)
    return subprocess.run(
        [sys.executable, str(MAIN_PY), *args],
        cwd=str(MAIN_PY.parent),
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


class EntryTests(unittest.TestCase):
    def test_writes_exact_line_with_single_trailing_newline(self):
        with tempfile.TemporaryDirectory() as tmp:
            output_dir = Path(tmp) / "output"
            result = run_main(output_dir)
            self.assertEqual(result.returncode, 0, result.stderr)

            entry_path = output_dir / "entry.txt"
            self.assertTrue(entry_path.is_file())
            raw = entry_path.read_bytes()
            self.assertEqual(raw, EXPECTED_OUTPUT)

            line = raw[:-1].decode("utf-8")
            self.assertEqual(line, EXPECTED_LINE)
            self.assertLessEqual(len(line), 200)

    def test_second_run_overwrites_file_cleanly(self):
        with tempfile.TemporaryDirectory() as tmp:
            output_dir = Path(tmp) / "output"
            first = run_main(output_dir)
            self.assertEqual(first.returncode, 0, first.stderr)

            entry_path = output_dir / "entry.txt"
            entry_path.write_text("stale content\n" * 20, encoding="utf-8")
            second = run_main(output_dir)
            self.assertEqual(second.returncode, 0, second.stderr)
            self.assertEqual(entry_path.read_bytes(), EXPECTED_OUTPUT)

    def test_output_dir_argument_overrides_environment(self):
        with tempfile.TemporaryDirectory() as tmp:
            env_dir = Path(tmp) / "from-env"
            arg_dir = Path(tmp) / "from-arg"
            result = run_main(env_dir, "--output-dir", str(arg_dir))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual((arg_dir / "entry.txt").read_bytes(), EXPECTED_OUTPUT)
            self.assertFalse((env_dir / "entry.txt").exists())

    def test_oserror_prints_error_and_exits_one(self):
        with tempfile.TemporaryDirectory() as tmp:
            output_file = Path(tmp) / "not-a-directory"
            output_file.write_text("blocker", encoding="utf-8")
            result = run_main(output_file)
            self.assertEqual(result.returncode, 1)
            self.assertIn("error:", result.stderr)
            self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
