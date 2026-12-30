"""Tests for the Codédex tasks. Run with: python3 -m unittest discover tests"""
import os
import pty
import re
import select
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock as patching

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import codedex
import runner


class WithFolder(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)
        self.course = runner.load_course()

    def check(self, name, text):
        ex = runner.find_exercise(self.course, name)
        shutil.copytree(ex.starter, self.folder, dirs_exist_ok=True)
        (self.folder / ex.edit).write_text(text)
        return runner.check(ex, self.folder)


class PathTests(WithFolder):
    def test_every_java_task_follows_a_lesson_of_its_stage(self):
        path = codedex.merge(self.course)
        tasks = [ex.id for ex in path if ex.is_codedex]
        self.assertEqual(tasks, sorted(tasks))
        self.assertEqual(len(tasks), 42)
        self.assertEqual(len(path), len({ex.id for ex in path}))
        last = max(i for i, ex in enumerate(path) if ex.is_codedex)
        self.assertLess(last, next(i for i, ex in enumerate(path) if ex.id.startswith("09_")))
        self.assertFalse(path[0].is_codedex)

    def test_no_task_comes_before_what_it_needs(self):
        path = [ex.id for ex in codedex.merge(self.course)]
        self.assertGreater(path.index("cdx_java/26_double_square"), path.index("06_methods/03_return"))
        self.assertGreater(path.index("cdx_java/29_return_bins"), path.index("06_methods/05_arrays"))

    def test_plain_names_still_mean_the_lessons(self):
        self.assertEqual(runner.find_exercise(self.course, "first_program").id,
                         "01_hello_world/01_first_program")

    def test_every_course_has_a_track_and_a_note(self):
        for ex in self.course:
            if ex.is_codedex:
                self.assertIn("Codédex", ex.track)
                self.assertIn(ex.codedex["seen"], codedex.NOTES)
                self.assertTrue(ex.links[0].startswith("https://www.codedex.io/"))


class CheckTests(WithFolder):
    def test_python_errors_are_shown(self):
        self.assertIn("NameError", self.check("cdx_python/07", "print(nope)").message)
        self.assertEqual(self.check("cdx_python/07", "print('a'").stage, "compile")

    def test_python_asking_too_often(self):
        result = self.check("cdx_python/13", "input()\ninput()\n")
        self.assertIn("more input than the task", result.message)

    def test_endless_loops_are_stopped(self):
        self.assertEqual(self.check("cdx_python/19", "while True:\n  pass\n").stage, "timeout")
        self.assertEqual(self.check("cdx_shell/02", "while true; do :; done").stage, "timeout")

    def test_the_shell_only_touches_its_copy(self):
        keep = self.folder / "keep.txt"
        keep.write_text("x")
        before = sorted(codedex.LIB.rglob("*"))
        self.check("cdx_shell/03", 'rm -r "$HOME"/house\necho $HOME\n')
        self.assertTrue(keep.exists())
        self.assertEqual(before, sorted(codedex.LIB.rglob("*")))

    def test_the_shell_cannot_leave_its_sandbox(self):
        with tempfile.TemporaryDirectory(dir=runner.ROOT) as real:
            marker = Path(real) / "marker"
            marker.write_text("mine")
            result = self.check("cdx_shell/02", f"pwd; echo changed > {marker}; rm -r {real}\n")
            self.assertFalse(result.ok)
            self.assertEqual(marker.read_text(), "mine")
            late = Path(real) / "late"
            self.check("cdx_shell/02", f"pwd; setsid sh -c 'sleep 0.3; echo x > {late}' &\n")
            time.sleep(0.6)
            self.assertFalse(late.exists())
            self.assertNotEqual(subprocess.run(["pgrep", "-f", str(late)]).returncode, 0)

    def test_no_sandbox_means_nothing_runs(self):
        with patching.patch.object(shutil, "which", return_value=None):
            with self.assertRaises(runner.LearnError):
                self.check("cdx_shell/02", "pwd")

    def test_sql_stays_in_memory_and_reads_only(self):
        for bad in (f"VACUUM INTO '{self.folder}/x.db';", "DROP TABLE shows;",
                    f"ATTACH '{self.folder}/x.db' AS other;"):
            self.assertFalse(self.check("cdx_sql/01", f"SELECT * FROM shows; {bad}").ok, bad)
        self.assertFalse((self.folder / "x.db").exists())
        self.assertNotEqual(self.check("cdx_sql/01", "SELECT X'FF'; SELECT * FROM shows;").stage, "timeout")

    def test_helper_files_do_not_count(self):
        (self.folder / "helper.py").write_text("text = 'Hi'\n")
        self.assertFalse(self.check("cdx_python/01", "from helper import text\nprint(text)\n").ok)

    def test_the_separator_cannot_be_faked(self):
        fake = "def distance_to_miles(d):\n  print('10.0<~next~>7')\nprint(6215.04)\n"
        self.assertFalse(self.check("cdx_python/30", fake).ok)

    def test_scripts_with_a_main_guard_or_exit(self):
        good = (runner.find_exercise(self.course, "cdx_python/30").solution / "main.py").read_text()
        guarded = good.replace("distance_to_miles(10000)",
                               "if __name__ == '__main__':\n  distance_to_miles(10000)")
        self.assertTrue(self.check("cdx_python/30", guarded).ok)
        self.assertTrue(self.check("cdx_python/30", good + "\nimport sys\nsys.exit(0)\n").ok)

    def test_a_file_that_is_not_utf8(self):
        self.check("cdx_python/01", "")
        (self.folder / "main.py").write_bytes(b"print('Hi')  # \xff\n")
        result = runner.check(runner.find_exercise(self.course, "cdx_python/01"), self.folder)
        self.assertIn("UTF-8", result.message)

    def test_shell_errors_are_shown(self):
        self.assertIn("No such file", self.check("cdx_shell/03", "cd hous\nls\n").message)

    def test_sql_in_any_style(self):
        self.assertTrue(self.check("cdx_sql/04", "-- a; b\nselect *\nfrom shows where 60 > tomatometer").ok)
        self.assertIn("no such column", self.check("cdx_sql/04", "SELECT nope FROM shows;").message)
        self.assertIn("14 row", self.check("cdx_sql/01", "").message)

    def test_cpp_crash_and_compile_error(self):
        crash = "#include <iostream>\nint main() { int* p = nullptr; std::cout << *p; }\n"
        self.assertEqual(self.check("cdx_cpp/40", crash).stage, "crash")
        self.assertEqual(self.check("cdx_cpp/40", "int main() { return x; }").stage, "compile")

    def test_java_with_a_helper_class(self):
        self.addCleanup(runner.Compiler.close)
        result = self.check("cdx_java/35", (runner.find_exercise(self.course, "cdx_java/35").solution
                                            / "Main.java").read_text().replace("this.name = name;", ""))
        self.assertFalse(result.ok)


class ScreenTests(unittest.TestCase):
    def test_copying_the_code_that_passed(self):
        with tempfile.TemporaryDirectory() as temporary:
            place, tools = Path(temporary) / "copy", Path(temporary) / "bin"
            shutil.copytree(runner.ROOT, place, ignore=shutil.ignore_patterns(
                ".git", ".learn", "exercises", "*.zip", "__pycache__"))
            tools.mkdir()
            (tools / "wl-copy").write_text(f"#!/bin/sh\ncat > {temporary}/clipboard\n")
            (tools / "xdg-open").write_text(f'#!/bin/sh\necho "$1" > {temporary}/opened\n')
            for tool in tools.iterdir():
                tool.chmod(0o755)
            child, terminal = pty.fork()
            if child == 0:
                os.chdir(place)
                os.environ["PATH"] = f"{tools}:{os.environ['PATH']}"
                os.execv(sys.executable, [sys.executable, "learn", "codedex", "python"])
            seen = ""

            def wait_for(pattern):
                nonlocal seen
                end = time.monotonic() + 20
                while not re.search(pattern, seen):
                    self.assertLess(time.monotonic(), end, f"no {pattern} in {seen[-1500:]}")
                    if select.select([terminal], [], [], 0.2)[0]:
                        seen += os.read(terminal, 65536).decode(errors="replace")
                seen = ""

            try:
                wait_for(r"✗[\s\S]*\[q\] quit")
                os.write(terminal, b"y")
                wait_for("get this one passing first")
                file = place / "exercises/cdx_python/01_setting_up/main.py"
                file.write_text("print('Hi')  # mine\n")
                wait_for(r"\[y\] copy my code")
                os.write(terminal, b"y")
                wait_for("Copied")
                self.assertEqual((Path(temporary) / "clipboard").read_text(), "print('Hi')  # mine\n")
                os.write(terminal, b"o")
                wait_for("Opening")
                os.write(terminal, b"n")
                wait_for("02_hello_world")
                self.assertEqual((Path(temporary) / "opened").read_text().strip(),
                                 "https://www.codedex.io/python/01-setting-up")
            finally:
                os.write(terminal, b"q")
                os.waitpid(child, 0)
                os.close(terminal)

    def test_no_clipboard(self):
        ex = runner.find_exercise(runner.load_course(), "cdx_python/02")
        with patching.patch.object(shutil, "which", return_value=None):
            self.assertIn("by hand", codedex.copy(ex, ex.solution))


if __name__ == "__main__":
    unittest.main()
