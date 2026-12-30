"""Tests for quizzes, assembly, style checks and mock exams."""
import dataclasses
import shutil
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock as fake

import test_runner  # noqa: F401  (finds the runner)
import runner
import mock

QUIZ = ({"name": "1", "answer": "AC", "choose": True, "why": "x"}, {"name": "2", "answer": "N/A", "also": ["Object"], "why": "y"})


class WithFolder(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)
        self.course = runner.load_course()


class QuizTests(WithFolder):
    def check(self, first, second):
        ex = dataclasses.replace(self.course[0], kind="quiz", edit="quiz.txt", questions=QUIZ)
        (self.folder / "quiz.txt").write_text(f"1. ask\n\nAnswer 1: {first}\n\nAnswer 2:{second}\n")
        return runner.check(ex, self.folder)

    def test_letters_in_any_order_and_style(self):
        for first in ("AC", "c, a", "(A) (C)", "a c"):
            self.assertTrue(self.check(first, " N/A").ok, first)
        self.assertTrue(self.check("AC", " java.lang.Object").ok)

    def test_an_empty_answer_does_not_take_the_next_line(self):
        self.assertEqual(self.check("", "N/A").message, "Still to answer: 1")

    def test_wrong_answers_are_named(self):
        self.assertIn("Look again at: 2", self.check("AC", "yes").message)

    def test_printed_letters_must_be_in_order(self):
        item = {"answer": "ACDE"}
        self.assertTrue(runner.is_right(item, "A C D E"))
        for wrong in ("EDCA", "ACCDE", "acde"):
            self.assertFalse(runner.is_right(item, wrong), wrong)

    def test_a_wrong_key_is_caught(self):
        item = {"name": "1", "answer": "B", "choose": True, "by": "compiles",
                "proof": "\n%%\nA: int x = 1;\nB: int x = 1.5;\n"}
        self.addCleanup(runner.Compiler.close)
        self.assertEqual(len(runner.unproved([item])), 1)


class AssemblyTests(WithFolder):
    def check(self, source, name="exit_code"):
        ex = runner.find_exercise(self.course, name)
        (self.folder / ex.edit).write_text(source)
        return runner.check(ex, self.folder)

    HEAD = ".intel_syntax noprefix\n.globl _start\n_start:\n"

    def test_the_wrong_exit_code_is_shown(self):
        result = self.check(self.HEAD + "mov rax, 60\nmov rdi, 3\nsyscall\n")
        self.assertIn("it was 3", result.message)

    def test_running_off_the_end_is_explained(self):
        self.assertIn("segmentation fault", self.check(self.HEAD + "nop\n").message)

    def test_a_missing_start_is_explained(self):
        self.assertIn("no _start label", self.check("# nothing\n").message)

    def test_errors_hide_the_folder(self):
        message = self.check(self.HEAD + "mvo rax, 1\n").message
        self.assertIn("exit.s:4: Error", message)
        self.assertNotIn(str(self.folder), message)

    def test_an_endless_loop_is_stopped(self):
        with fake.patch.object(runner, "RUN_TIMEOUT", 1), \
                fake.patch.object(runner.run_limited, "__defaults__", ("", 1, None, None)):
            self.assertEqual(self.check(self.HEAD + "jmp _start\n").stage, "timeout")

    def test_a_spoiled_register_is_noticed(self):
        result = self.check(".intel_syntax noprefix\n.globl frame\nframe:\nadd rdx, rdx\nadd rdi, rdx\n"
                            "add rsi, rdx\nmov rax, rdi\nimul rax, rsi\nmov r13, 1\nret\n", "01_function")
        self.assertIn("rbx, rbp and r12 to r15", result.message)

    def test_a_missing_line_ending_is_noticed(self):
        source = (runner.find_exercise(self.course, "04_hello").solution / "hello.s").read_text()
        result = self.check(source.replace("rdx, len", "rdx, len - 1"), "04_hello")
        self.assertIn("21 bytes were expected and your program wrote 20", result.message)

    def test_comments(self):
        self.assertNotIn("imul", runner.without_comments("mov rax, 1 # imul\n", assembly=True))
        self.assertIn("#1", runner.without_comments('.ascii "#1"', assembly=True))

    def test_the_tracks_are_separate(self):
        tracks = {ex.track for ex in self.course if ex.is_assembly}
        self.assertEqual(tracks, {"Assembly"})


class ShapeTests(WithFolder):
    def problems(self, rule, body):
        self.addCleanup(runner.Compiler.close)
        path = self.folder / "A.java"
        path.write_text("class A {\n" + body + "\n}\n")
        return runner.check_shape(rule, path)

    def test_functional_code_is_accepted(self):
        self.assertEqual(self.problems("functional", """private A() { }
            int f(List<String> x) throws Exception {
              return g("a ? b : c; for", y -> y + 1);
            }"""), "")

    def test_everything_else_is_not(self):
        for body in ("return x > 1 ? List.<A>of() : null;", "int y = 1; return y;",
                     "return g(y -> { return y; });", "for (;;) { }",
                     "return switch (x) { default -> 1; };"):
            self.assertNotEqual(self.problems("functional", f"Object f(int x) {{ {body} }}"), "", body)

    def test_questions_about_types(self):
        ask = "boolean %s(Object o) { return o instanceof A && getClass() == o.getClass(); }"
        self.assertEqual(self.problems("no-type-questions", ask % "equals"), "")
        self.assertIn("Line 2 uses instanceof", self.problems("no-type-questions", ask % "same"))

    def test_casts(self):
        self.assertEqual(self.problems("no-casts", "int f(long x) { return (int) x; }"), "")
        self.assertNotEqual(self.problems("no-casts", "<U> U f(Object x) { return (U) x; }"), "")


@unittest.skipUnless((runner.ROOT / "CS2030S.zip").exists(), "needs the course's zip")
class StyleTests(WithFolder):
    def test_problems_are_found(self):
        path = self.folder / "Bad.java"
        path.write_text("class Bad {\n   int X_y = 1;\n}\n")
        rules = {rule for _, _, rule in runner.check_style([path])}
        self.assertEqual(rules, {"Indentation", "MemberName"})

    def test_good_code_has_none(self):
        path = self.folder / "Good.java"
        path.write_text("class Good {\n  private int size = 1;\n}\n")
        self.assertEqual(runner.check_style([path]), [])

    def test_without_the_zip(self):
        with self.assertRaisesRegex(runner.LearnError, "needs CS2030S.zip"):
            runner.style_tools(self.folder)


class MockTests(WithFolder):
    def setUp(self):
        super().setUp()
        self.addCleanup(runner.Compiler.close)
        self.mocks = mock.load_mocks()

    def test_an_empty_paper_gets_nothing(self):
        item = mock.find_mock(self.mocks, "quiz")
        shutil.copytree(item.starter, self.folder, dirs_exist_ok=True)
        self.assertEqual(mock.mark(item, self.folder)[2], 0)

    def test_a_missing_paper_gets_nothing(self):
        self.assertEqual(mock.mark(mock.find_mock(self.mocks, "quiz"), self.folder)[2], 0)

    def test_one_broken_file_does_not_spoil_the_rest(self):
        item = mock.find_mock(self.mocks, "pe2a")
        shutil.copytree(item.source / "solution", self.folder, dirs_exist_ok=True)
        shutil.copyfile(item.starter / "Transformer.java", self.folder / "Transformer.java")
        (self.folder / "Q7.java").write_text("class Q7 { oops }")
        marks = {part.name: part.got for part in mock.mark(item, self.folder)[0]}
        self.assertEqual((marks["Question 7"], marks["Question 6"]), (0, 3))

    def test_edited_tests_do_not_count(self):
        item = mock.find_mock(self.mocks, "pe1a")
        shutil.copytree(item.starter, self.folder, dirs_exist_ok=True)
        for path in item.tests.glob("*.java"):
            (self.folder / path.name).write_text(
                f'class {path.stem} {{ public static void main(String[] a) '
                '{ System.out.println("All 9 checks passed."); } }')
        self.assertEqual(mock.mark(item, self.folder)[2], 0)

    def test_work_after_the_deadline_does_not_count(self):
        folder, saved, now = self.folder / "work", self.folder / "saved", time.time()
        folder.mkdir()
        (folder / "paper.txt").write_text("in time")
        mock.keep(folder, saved, now + 5)
        (folder / "paper.txt").write_text("too late")
        (folder / "New.java").write_text("too late")
        mock.keep(folder, saved, now - 5)
        self.assertEqual((saved / "paper.txt").read_text(), "in time")
        self.assertFalse((saved / "New.java").exists())

    def test_work_saved_in_time_while_away_counts(self):
        folder, saved = self.folder / "work", self.folder / "saved"
        folder.mkdir()
        (folder / "paper.txt").write_text("in time")
        time.sleep(0.05)
        mock.keep(folder, saved, time.time() - 0.01)
        self.assertEqual((saved / "paper.txt").read_text(), "in time")

    def test_time_left_survives_leaving(self):
        progress = runner.Progress(self.folder)
        item = self.mocks[0]
        mock.history(progress, item)["started"] = time.time() - 60
        progress.save()
        again = mock.history(runner.Progress(self.folder), item)
        self.assertLess(again["started"], time.time() - 59)


if __name__ == "__main__":
    unittest.main()
