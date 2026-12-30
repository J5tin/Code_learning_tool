"""Tests for the other languages of the Codédex tasks: what happens when code is wrong.

`./learn verify` shows that good solutions pass. Here are crashes, endless loops, missing tools
and attempts to get out of the practice folder.
"""
import dataclasses
import re
import re._parser as parser
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock as patching

import test_codedex
from test_codedex import codedex, runner

HAS_LIBRARIES = (runner.ROOT / ".venv").is_dir()
HAS_REACT = (codedex.LIB / "react" / "node_modules").is_dir()


class Languages(test_codedex.WithFolder):
    def message(self, name, text):
        result = self.check(name, text)
        self.assertFalse(result.ok)
        return result.message

    def test_javascript(self):
        self.assertEqual(self.check("cdx_js/01", "while (true) {}").stage, "timeout")
        self.assertIn("nope is not defined", self.message("cdx_js/02", "nope();"))
        self.assertEqual(self.check("cdx_js/02", "let = = 3;").stage, "compile")

    def test_other_values(self):
        right = "let hour = 9; // hour = 1\nif (hour < 12) { console.log('Good morning'); }"
        self.assertTrue(self.check("cdx_js/12", right).ok)
        self.assertIn("Another try, with hour at 12", self.message("cdx_js/12", right.replace("<", "<=")))
        other = right.replace("hour", "hours")
        self.assertIn("variable called hour", self.message("cdx_js/12", other))

    def test_with_value(self):
        for source, name, wanted in (
                ("let a = [1,\n 2]; b", "a", "let a = 9; b"),
                ("if (a == 1) {}\na = 'x;y'\nb", "a", "if (a == 1) {}\na = 9\nb"),
                ("const o = { used: true, n: 1 };", "used", "const o = { used: 9, n: 1 };"),
                ('o = {"used": true}', "used", 'o = {"used": 9}'),
                ("int a; a = f(1, 2);", "a", "int a; a = 9;"),
                ("banana = 1; f(a => 2)", "a", None)):
            self.assertEqual(codedex.with_value(source, name, "9"), wanted)

    def test_answers_that_must_differ(self):
        item = {"pattern": "", "message": ""}
        ex = dataclasses.replace(next(e for e in self.course if e.id.startswith("cdx_js/12")), codedex={
            "checks": [{"stdin": "a", "match": [item]}, {"stdin": "b", "match": [item]}], "differ": "The same!"})
        self.assertEqual(codedex.judge(ex, lambda stdin: (None, "x"))[0].message, "The same!")
        self.assertIsNone(codedex.judge(ex, lambda stdin: (None, stdin))[0])

    def test_lua(self):
        self.assertEqual(self.check("cdx_lua/02", "while true do end").stage, "timeout")
        self.assertIn("main.lua:1", self.message("cdx_lua/02", "nope()"))

    def test_a_page_that_is_empty(self):
        for name in ("cdx_html/05", "cdx_css/05"):
            self.assertNotIn("Error:", self.message(name, ""))

    def test_a_server_that_never_listens(self):
        self.assertIn("never started", self.message("cdx_node/20", "console.log('Hi');"))

    def test_git_stays_in_its_sandbox(self):
        with tempfile.TemporaryDirectory(dir=runner.ROOT) as real:
            (Path(real) / "mine").write_text("x")
            self.message("cdx_git/03", f"git init\nrm -r {real}\ngit config --global user.name Eve\n")
            self.assertTrue((Path(real) / "mine").exists())

    @unittest.skipUnless(HAS_REACT, "needs npm install")
    def test_react(self):
        self.assertIn("App.js, line 1", self.message("cdx_react/03", "export default function App() { return <h1> }"))
        self.assertIn("nope", self.message("cdx_react/03", "export default function App() { return nope; }"))
        message = self.message("cdx_react/08", "const App = () => <ul>{[<li>a</li>, <li>b</li>]}</ul>;\n"
                                               "export default App;")
        self.assertNotIn("%s", message)
        self.assertEqual(self.check("cdx_react/03", "while (true) {}\nexport default 1;").stage, "timeout")

    def test_games(self):
        self.assertIn("new Phaser.Game", self.message("cdx_phaser/03", "const config = {};"))
        self.assertIn("nope", self.message("cdx_p5js/01", "function setup() { nope(); }"))
        self.assertEqual(self.check("cdx_p5js/01", "function setup() { while (true) {} }").stage, "timeout")

        ring = "function setup() { createCanvas(400, 400); }\n%s if (mouseIsPressed) %s }"
        for start, circle, good in (("function draw() {", "ellipse(mouseX, mouseY, 20);", True),
                                    ("function draw() {", "{ translate(mouseX, mouseY); circle(0, 0, 20); }", True),
                                    ("function draw() { ellipseMode(CORNER);", "ellipse(mouseX, mouseY, 20);", False),
                                    ("const draw = () => {", "ellipse(mouseX, mouseY, 20);", False)):
            self.assertEqual(self.check("cdx_p5js/01", ring % (start, circle)).ok, good, start + circle)

    @unittest.skipUnless(HAS_LIBRARIES, "needs the Python libraries")
    def test_data(self):
        self.assertIn("NameError", self.message("cdx_numpy/02", "print(nope)"))
        table = "import numpy as np\nnotifications = np.array([1, 2, 3, 4, 5, 6, 7])\nprint(notifications%s)"
        self.assertTrue(self.check("cdx_numpy/03", table % "").ok)
        self.assertEqual(self.message("cdx_numpy/03", table % "[:1]"), "Print the whole array.")

    @unittest.skipUnless(shutil.which("dotnet"), "needs the .NET SDK")
    def test_csharp(self):
        crash = "class Program { static void Main() { int[] a = new int[1]; System.Console.WriteLine(a[3]); } }"
        self.assertIn("IndexOutOfRange", self.message("cdx_csharp/02", crash))
        self.assertIn("Program.cs, line 1", self.message("cdx_csharp/02", "class Program { int x = \"a\"; }"))
        endless = "class Program { static void Main() { while (true) { } } }"
        self.assertEqual(self.check("cdx_csharp/02", endless).stage, "timeout")


class MissingTools(test_codedex.WithFolder):
    def test_the_message_says_what_to_install(self):
        for name, wanted in (("cdx_js/02", "nodejs"), ("cdx_lua/02", "lua"), ("cdx_csharp/02", "dotnet-sdk"),
                             ("cdx_cpp/02", "gcc"), ("cdx_git/03", "bubblewrap")):
            with patching.patch.object(shutil, "which", return_value=None):
                with self.assertRaises(runner.LearnError) as failure:
                    self.check(name, "x")
            self.assertIn(f"sudo pacman -S {wanted}", str(failure.exception))

    def test_missing_libraries(self):
        with tempfile.TemporaryDirectory() as empty:
            with patching.patch.object(runner, "ROOT", Path(empty)), \
                    patching.patch.object(codedex.subprocess, "run") as run:
                run.return_value.returncode = 1
                with self.assertRaises(runner.LearnError) as failure:
                    codedex.python_with("numpy")
                self.assertIn("pip", str(failure.exception))
            with patching.patch.object(codedex, "LIB", Path(empty)):
                with self.assertRaises(runner.LearnError) as failure:
                    self.check("cdx_react/03", "x")
                self.assertIn("npm install", str(failure.exception))


class PatternTests(unittest.TestCase):
    def test_no_pattern_can_match_a_line_in_many_ways(self):
        """(.*\\S.*\\n){4} tries every place of \\S on every line, which can take years."""
        def patterns(value):
            if isinstance(value, dict):
                for key, inner in value.items():
                    if key == "pattern":
                        yield inner
                    else:
                        yield from patterns(inner)
            elif isinstance(value, list):
                for inner in value:
                    yield from patterns(inner)

        for ex in runner.load_course():
            if ex.is_codedex:
                for pattern in [*patterns(ex.codedex), *patterns(ex.needs)]:
                    parser.parse(pattern, re.M)
                    self.assertNotIn(r".*\S.*", pattern, ex.id)


if __name__ == "__main__":
    unittest.main()
