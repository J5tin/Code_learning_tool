"""Tests for the runner itself. Run with: python3 -m unittest discover tests"""
import contextlib
import dataclasses
import datetime as dt
import io
import os
import pty
import signal
import sys
import tempfile
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import runner

DAY = dt.date(2027, 1, 1)


class WithFolder(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)
        self.course = runner.load_course()
        self.ex = self.course[0]


class JavaTests(WithFolder):
    def check(self, body):
        source = ("public class FirstProgram {\n  public static void main(String[] args) {\n"
                  + body + "\n  }\n}\n")
        (self.folder / "FirstProgram.java").write_text(source)
        return runner.check(self.ex, self.folder)

    def test_pass(self):
        self.assertTrue(self.check('System.out.println("Hello, Java!");').ok)

    def test_endless_loop_is_stopped(self):
        started = time.monotonic()
        self.assertEqual(self.check("while (true) { }").stage, "timeout")
        self.assertLess(time.monotonic() - started, 20)

    def test_endless_printing_is_stopped(self):
        result = self.check('while (true) { System.out.println("x"); }')
        self.assertIn("printed far too much", result.message)

    def test_short_flood_is_not_graded(self):
        result = self.check('System.out.println("Hello, Java!" + " ".repeat(70000) + "junk");')
        self.assertIn("printed far too much", result.message)

    def test_crash_shows_the_exception(self):
        result = self.check("int[] a = new int[1]; System.out.println(a[3]);")
        self.assertEqual(result.stage, "crash")
        self.assertIn("ArrayIndexOutOfBoundsException", result.message)

    def test_right_output_then_crash_fails(self):
        result = self.check('System.out.println("Hello, Java!"); throw new RuntimeException();')
        self.assertEqual(result.stage, "crash")

    def test_compile_error_hides_the_folder(self):
        result = self.check("int x = 1")
        self.assertEqual(result.stage, "compile")
        self.assertNotIn(str(self.folder), result.message)
        self.assertIn("semicolon", result.message)


    def test_stdin_reaches_the_program(self):
        self.ex = dataclasses.replace(self.ex, cases=({"stdin": "Ada\n", "stdout": "Hi Ada"},))
        body = 'System.out.println("Hi " + new java.util.Scanner(System.in).nextLine());'
        self.assertTrue(self.check(body).ok)


    def test_compiler_recovers_after_it_is_killed(self):
        self.assertTrue(self.check('System.out.println("Hello, Java!");').ok)
        compiler = runner.Compiler.local.compiler
        compiler.process.kill()
        compiler.process.wait()
        self.assertTrue(self.check('System.out.println("Hello, Java!");').ok)

    def test_slow_compile_is_stopped(self):
        runner.Compiler.run(["-version"])
        pid = runner.Compiler.local.compiler.process.pid
        os.kill(pid, signal.SIGSTOP)
        while "State:\tT" not in Path(f"/proc/{pid}/status").read_text():
            time.sleep(0.01)  # wait until it really is frozen
        self.assertEqual(runner.Compiler.run(["-version"], timeout=0.2).problem, "timeout")
        self.assertTrue(self.check('System.out.println("Hello, Java!");').ok)


def tearDownModule():
    runner.Compiler.close()


class AdviceTests(WithFolder):
    """Compile real mistakes, so the advice is tested against javac's actual wording."""

    def advice(self, *statements, opening="{", ending="  }\n}\n"):
        (self.folder / "FirstProgram.java").write_text(
            f"public class FirstProgram {{\n  public static void main(String[] args) {opening}\n"
            + "\n".join(statements) + "\n" + ending)
        return runner.check(self.ex, self.folder).message.partition("In plain English: ")[2]

    def test_advice_matches_the_first_mistake(self):
        fine = 'System.out.println("a");'
        self.assertIn("semicolon", self.advice('System.out.println("a")'))
        self.assertIn("opening brace", self.advice(fine, opening=""))
        self.assertIn("backslash", self.advice('System.out.println(""a b"");'))
        self.assertIn("closing double quote", self.advice('System.out.println("a);',
                                                          'System.out.println("b")'))
        self.assertIn("outside the class", self.advice(fine, ending="  }\n}\n}\n"))
        self.assertIn("written twice", self.advice('System.out.println("a\\q");'))


class SessionTests(WithFolder):
    """Drive a session directly, with a stand-in for the Java check."""

    def setUp(self):
        super().setUp()
        real = runner.check
        self.addCleanup(setattr, runner, "check", real)
        runner.check = lambda ex, folder: runner.Result(
            "Hello, Java!" in (folder / ex.edit).read_text(), "output", "")
        self.progress = runner.Progress(self.folder)

    def session(self, base="exercises", reviewing=False):
        session = runner.Session(self.course, self.progress, self.folder / base, [self.ex],
                                 reviewing=reviewing)
        self.quietly(session.open, self.ex)
        return session

    def quietly(self, action, *arguments):
        with contextlib.redirect_stdout(io.StringIO()):
            return action(*arguments)

    def write(self, session, text):
        (session.folder / self.ex.edit).write_text(text)
        self.quietly(session.recheck)

    def test_reset_keeps_the_old_work(self):
        session = self.session()
        self.write(session, "my work")

        class Yes:
            forget = staticmethod(lambda: None)
            read = staticmethod(lambda: "y")

        self.quietly(session.reset, Yes)
        self.assertTrue(session.folder.joinpath(self.ex.edit).read_text().startswith("public"))
        saved = list((self.folder / ".learn" / "backups").glob(f"*/{self.ex.edit}"))
        self.assertEqual([path.read_text() for path in saved], ["my work"])

    def test_solution_needs_an_attempt(self):
        session = self.session()
        self.quietly(session.solution)
        self.assertFalse(session.show_solution)
        self.write(session, "my try")
        self.quietly(session.solution)
        self.assertTrue(session.show_solution)
        self.write(session, "Hello, Java!")
        self.assertTrue(self.progress.data["done"][self.ex.id]["assisted"])

    def test_revealed_review_comes_back_tomorrow(self):
        self.progress.mark_done(self.ex, DAY)
        self.progress.mark_reviewed(self.ex, DAY, assisted=False)
        session = self.session("review", reviewing=True)
        self.write(session, "my try")
        self.quietly(session.solution)
        self.write(session, "Hello, Java!")
        entry = runner.Progress(self.folder).data["done"][self.ex.id]
        self.assertTrue(entry["assisted"])
        self.assertEqual(entry["level"], 0)


class KeyTests(unittest.TestCase):
    def test_keys_pressed_together_are_all_kept(self):
        parent, child = pty.openpty()
        saved = sys.stdin
        try:
            with os.fdopen(child) as sys.stdin, runner.Keys() as keys:
                os.write(parent, b"hq")
                self.assertEqual([keys.read(1), keys.read(1), keys.read(0)], ["h", "q", None])
                os.write(parent, b"\x1b[A")
                self.assertEqual(keys.read(1), "")
        finally:
            sys.stdin = saved
            os.close(parent)


class LimitTests(unittest.TestCase):
    def test_leftover_children_are_stopped(self):
        ran = runner.run_limited(["sh", "-c", "sleep 60 & echo $!"])
        time.sleep(0.2)
        status = Path(f"/proc/{ran.stdout.strip()}/status")
        self.assertTrue(not status.exists() or "Z (zombie)" in status.read_text())


class ProgressTests(WithFolder):
    def test_survives_reload(self):
        runner.Progress(self.folder).mark_done(self.ex, DAY)
        self.assertTrue(runner.Progress(self.folder).is_done(self.ex))

    def test_review_spacing(self):
        progress = runner.Progress(self.folder)
        progress.mark_done(self.ex, DAY)
        self.assertEqual(progress.due(self.course, DAY), [])
        later = DAY + dt.timedelta(days=1)
        self.assertEqual(progress.due(self.course, later), [self.ex])
        progress.mark_reviewed(self.ex, later, assisted=False)
        self.assertEqual(progress.data["done"][self.ex.id]["due"], "2027-01-05")
        progress.mark_reviewed(self.ex, later, assisted=True)
        self.assertEqual(progress.data["done"][self.ex.id]["due"], "2027-01-03")

    def test_revealed_solution_counts_as_assisted(self):
        progress = runner.Progress(self.folder)
        progress.reveal(self.ex)
        progress.mark_done(self.ex, DAY)
        self.assertTrue(progress.data["done"][self.ex.id]["assisted"])

    def test_second_session_is_refused(self):
        with runner.lock(self.folder):
            with self.assertRaises(runner.LearnError):
                runner.lock(self.folder)

    def test_damaged_file_is_reported(self):
        (self.folder / ".learn").mkdir()
        (self.folder / ".learn" / "progress.json").write_text("{oops")
        with self.assertRaises(runner.LearnError):
            runner.Progress(self.folder)


class FileTests(WithFolder):
    def test_prepare_never_overwrites(self):
        work = runner.prepare(self.ex, self.folder) / self.ex.edit
        work.write_text("mine")
        runner.prepare(self.ex, self.folder)
        self.assertEqual(work.read_text(), "mine")

    def test_back_up_keeps_the_work(self):
        (runner.prepare(self.ex, self.folder) / self.ex.edit).write_text("mine")
        saved = runner.back_up(self.ex, self.folder, self.folder)
        self.assertEqual((saved / self.ex.edit).read_text(), "mine")

    def test_missing_file_is_not_an_attempt(self):
        work = runner.prepare(self.ex, self.folder)
        self.assertFalse(runner.is_attempt(self.ex, work))
        (work / self.ex.edit).unlink()
        self.assertFalse(runner.is_attempt(self.ex, work))
        (work / self.ex.edit).write_text("mine")
        self.assertTrue(runner.is_attempt(self.ex, work))

    def test_atomic_save_is_noticed(self):
        work = runner.prepare(self.ex, self.folder)
        before = runner.snapshot(work)
        (work / "new").write_bytes((work / self.ex.edit).read_bytes())
        (work / "new").replace(work / self.ex.edit)
        self.assertNotEqual(before, runner.snapshot(work))


class OutputTests(unittest.TestCase):
    def test_long_lines_are_cut(self):
        self.assertLess(len(runner.compare_output("a", "x" * 60000)), 1000)

    def test_comments_are_removed_but_quotes_kept(self):
        self.assertEqual(runner.without_comments('a("// b"); // c').strip(), 'a("// b");')

    def test_ignores_trailing_space_only(self):
        self.assertEqual(runner.compare_output("a\nb\n", "a \nb"), "")
        self.assertNotEqual(runner.compare_output("a\nb", " a\nb"), "")
        self.assertNotEqual(runner.compare_output("a\nb", "a\n\nb"), "")

    def test_escape_codes_are_removed(self):
        self.assertNotIn("\x1b", runner.clean("\x1b[2Jhello"))


if __name__ == "__main__":
    unittest.main()
