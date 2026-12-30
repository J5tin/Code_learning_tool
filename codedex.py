"""Exercises that match Codédex tasks, for all their languages.

They live in course/cdx_*. Many Codédex tasks are open ("print your own name"), so
the output is mostly checked with patterns, not word for word. The extra settings are in the
[codedex] table of exercise.toml:

given   true if the file starts with code that is not the learner's
seen    how much of the real task was public: "page", "solution" or "none"
checks  runs of the program: stdin, times, and what every run (match) or some run (some) prints
calls   code to try against the learner's functions, and what it gives or prints
wants   SQL whose results the learner's file must also show; "state" compares tables afterwards
files   for the command line: a path and a pattern for its text, or "dir" or "gone"
swaps   more runs with other values for the learner's own variables (set), or with code put before
        theirs (before), such as a Math.random that is not random
differ  what to say if two of the checks print the same
setup   for Git: commands that prepare the practice folder (after: what must be true at the end)
page    for web pages: JavaScript that must be true on the page (see course/lib/page.js)
requests  for servers: what to send, and the status, text and log to expect
ends_in the folder the commands must finish in
shows   for SQL that changes tables: what the last result must be, as a query
own_home  true if the program writes to the home folder, which is then the folder of the task
may_fail  true if a failing unit test is part of the task
"""
import dataclasses
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import runner
from runner import Result

COURSES = {
    "java": "cdx_java",
    "java2": "cdx_java2",
    "python": "cdx_python",
    "python2": "cdx_python2",
    "cpp": "cdx_cpp",
    "dsa": "cdx_dsa",
    "shell": "cdx_shell",
    "sql": "cdx_sql",
    "js": "cdx_js",
    "js2": "cdx_js2",
    "html": "cdx_html",
    "css": "cdx_css",
    "node": "cdx_node",
    "git": "cdx_git",
    "lua": "cdx_lua",
    "csharp": "cdx_csharp",
    "react": "cdx_react",
    "numpy": "cdx_numpy",
    "pandas": "cdx_pandas",
    "matplotlib": "cdx_matplotlib",
    "ml": "cdx_ml",
    "genai": "cdx_genai",
    "p5js": "cdx_p5js",
    "phaser": "cdx_phaser",
}
TRACKS = {
    "cdx_java": "Codédex: Java",
    "cdx_java2": "Codédex: Intermediate Java",
    "cdx_python": "Codédex: Python",
    "cdx_python2": "Codédex: Intermediate Python",
    "cdx_cpp": "Codédex: C++",
    "cdx_dsa": "Codédex: Data Structures & Algorithms",
    "cdx_shell": "Codédex: Command Line",
    "cdx_sql": "Codédex: SQL",
    "cdx_js": "Codédex: JavaScript",
    "cdx_js2": "Codédex: Intermediate JavaScript",
    "cdx_html": "Codédex: HTML",
    "cdx_css": "Codédex: CSS",
    "cdx_node": "Codédex: Node.js",
    "cdx_git": "Codédex: Git & GitHub",
    "cdx_lua": "Codédex: Lua",
    "cdx_csharp": "Codédex: C#",
    "cdx_react": "Codédex: React",
    "cdx_numpy": "Codédex: NumPy",
    "cdx_pandas": "Codédex: pandas",
    "cdx_matplotlib": "Codédex: Matplotlib",
    "cdx_ml": "Codédex: Machine Learning",
    "cdx_genai": "Codédex: Generative AI",
    "cdx_p5js": "Codédex: p5.js",
    "cdx_phaser": "Codédex: Phaser",
}
NOTES = {
    "page": "",
    "solution": "Only Codédex's sample solution was public, not its wording. "
                "Compare the task on its page before you paste.",
    "none": "Codédex's task was not public, so this one only practises the topic. "
            "Read the task on its page; your code may need changes.",
}
LIB = runner.ROOT / "course" / "lib"
MARK = f"<~{secrets.token_hex(8)}~>"  # between the answers of the calls; no program can know it


# Tasks that need a later lesson than the one with their link.
WAITS = {"cdx_java/26_double_square": "06_methods/03_return",
         "cdx_java/29_return_bins": "06_methods/05_arrays"}
TOOLS = {".js": ("node", "nodejs"), ".html": ("node", "nodejs"), ".css": ("node", "nodejs"),
         ".cpp": ("g++", "gcc"), ".lua": ("lua", "lua"), ".sh": ("bwrap", "bubblewrap"),
         ".java": ("javac", "jdk-openjdk"), ".cs": ("dotnet", "dotnet-sdk")}
# Courses whose tasks import something that does not come with Python.
LIBRARY_TIMEOUT = 20
LIBRARIES = {"cdx_numpy": "numpy", "cdx_pandas": "pandas", "cdx_matplotlib": "matplotlib, pandas",
             "cdx_ml": "sklearn, pandas"}


def needs_no_java(course, name):
    """True for the name of a Codédex task in another language."""
    found = [ex for ex in course if name and name in ex.id]
    return bool(found) and all(ex.is_codedex and not ex.edit.endswith(".java") for ex in found)


def merge(course):
    """The main path: each Java lesson, then the Codédex tasks it prepares for, in order."""
    tasks = [ex for ex in course if ex.id.startswith("cdx_java/")]
    path, seen, linked = [], set(), set()
    for ex in course:
        if ex.is_assembly or ex.is_codedex:
            continue
        path.append(ex)
        seen.add(ex.id)
        linked.update(ex.links)
        ready = max((n for n, task in enumerate(tasks, 1) if task.links[0] in linked), default=0)
        for task in tasks[:ready]:  # with any earlier ones that have no lesson of their own
            if WAITS.get(task.id, ex.id) not in seen:
                break
            path.append(tasks.pop(0))
    return path + tasks


# ---------------------------------------------------------------- checking


def check(ex, folder):
    if ex.kind == "quiz":
        return runner.check_quiz(ex, folder)
    if not (folder / ex.edit).is_file():
        return Result(False, "missing", f"Cannot find {ex.edit}.")
    try:
        (folder / ex.edit).read_bytes().decode()
    except UnicodeDecodeError:
        return Result(False, "source", f"{ex.edit} is not saved as UTF-8. Choose that encoding in "
                      "your editor and save again.")
    tool, package = TOOLS.get(Path(ex.edit).suffix, ("python3", "python"))
    if not shutil.which(tool):
        raise runner.LearnError(f"This course needs {tool}. Install it with:\n  sudo pacman -S {package}")
    with tempfile.TemporaryDirectory(prefix="learn-") as temporary:
        run = {".java": run_java, ".py": run_python, ".sh": run_shell, ".sql": run_sql, ".cpp": run_cpp,
               ".js": run_js, ".lua": run_lua, ".cs": run_csharp}
        special = {"cdx_react": run_react, "cdx_p5js": run_game, "cdx_phaser": run_game}
        task = special.get(ex.id.partition("/")[0]) or (
            run_page if "page" in ex.codedex else run[Path(ex.edit).suffix])
        # Only the files of the task, so that nothing passes thanks to a file that is not handed in.
        staged = Path(temporary) / "staged"
        shutil.copytree(ex.starter, staged)
        for path in staged.rglob("*"):
            mine = folder / path.relative_to(staged)
            if path.is_file() and mine.is_file():
                shutil.copyfile(mine, path)
        failure, shown = task(ex, staged, Path(temporary))
        # A picture or a page to look at, next to the learner's file.
        for name in ("plot.png", "preview.html"):
            made = Path(temporary) / name
            if made.is_file() and runner.ROOT / "course" not in folder.resolve().parents:
                shutil.copyfile(made, folder / name)
    if failure:
        return failure
    problem = check_text(ex, (folder / ex.edit).read_text(errors="replace"))
    if problem:
        return Result(False, "source", problem)
    for swap in ex.codedex.get("swaps", []):
        failure = try_swap(ex, folder, swap, task)
        if failure:
            return failure
    if not shown.strip():
        return Result(True, "pass", "It works.")
    return Result(True, "pass", "It works. Your output:\n\n" + runner.cut(shown.strip("\n")))


def with_value(source, name, value):
    """The source with another value in the first assignment to name, or None if there is none."""
    found = re.search(rf"\b{name}[\"']?\s*(=(?![=>])|:)\s*", source)
    if not found:
        return None
    end, depth, quote = found.end(), 0, ""
    while end < len(source):
        char = source[end]
        if quote:
            if char == "\\":
                end += 1
            elif char == quote:
                quote = ""
        elif char in "\"'`":
            quote = char
        elif char in "([{":
            depth += 1
        elif char in ")]}" and depth:
            depth -= 1
        elif not depth and (char in ";\n)]}" or char == "," and found[1] == ":"):
            break
        end += 1
    return source[:found.end()] + value + source[end:]


def try_swap(ex, folder, swap, task):
    """Run the learner's program once more with other values. Gives a failure or None."""
    source = without_comments((folder / ex.edit).read_text(errors="replace"), Path(ex.edit).suffix)
    for name, value in swap.get("set", {}).items():
        source = with_value(source, name, value)
        if source is None:
            return Result(False, "source", f"Make a variable called {name}, and give it its value with =")
    again = dataclasses.replace(ex, codedex={**ex.codedex, "checks": [swap], "calls": []})
    with tempfile.TemporaryDirectory(prefix="learn-") as temporary:
        staged = Path(temporary) / "staged"
        shutil.copytree(folder, staged, ignore=shutil.ignore_patterns("node_modules"))
        (staged / ex.edit).write_text(swap.get("before", "") + source)
        failure, _ = task(again, staged, Path(temporary))
    values = " and ".join(f"{name} at {value}" for name, value in swap.get("set", {}).items())
    if failure and values:
        return Result(False, failure.stage, f"Another try, with {values}:\n\n{failure.message}")
    return failure


def without_comments(source, suffix):
    if suffix in (".java", ".cpp", ".cs"):
        return runner.without_comments(source)
    if suffix == ".html":
        return re.sub(r"<!--[\s\S]*?-->", " ", source)
    if suffix == ".css":
        return re.sub(r"/\*[\s\S]*?\*/", " ", source)
    if suffix in (".js", ".lua"):
        quoted = r"""("(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|`(?:\\.|[^`\\])*`)"""
        comment = r"/\*[\s\S]*?\*/|//[^\n]*" if suffix == ".js" else r"--\[\[[\s\S]*?\]\]|--[^\n]*"
        return re.sub(quoted + "|" + comment, lambda m: m.group(1) or " ", source)
    comment = "--" if suffix == ".sql" else "#"
    quoted = r'("""[\s\S]*?"""|\'\'\'[\s\S]*?\'\'\'|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\')'
    return re.sub(quoted + "|" + comment + r"[^\n]*", lambda m: m.group(1) or " ", source)


def check_text(ex, source):
    code = without_comments(source, Path(ex.edit).suffix)
    for need in ex.needs:
        found = re.search(need["pattern"], source if need.get("raw") else code, flags=re.M)
        if bool(found) == need.get("absent", False):
            return need["message"]
    return ""


def judge(ex, launch):
    """Run every check. launch(stdin) gives (failure or None, printed)."""
    first, seen = "", []
    for item in ex.codedex.get("checks") or [{}]:
        stdin = item.get("stdin", "")
        given = f"With this input:\n{runner.indent(stdin.rstrip(), '  ')}\n\n" if stdin else ""
        outputs = []
        for _ in range(item.get("times", 1)):
            failure, printed = launch(stdin)
            if failure:
                return Result(False, failure.stage, given + failure.message), ""
            outputs.append(printed)
            for wanted in item.get("match", []):
                if not re.search(wanted["pattern"], printed, flags=re.M):
                    return Result(False, "output", given + wanted["message"] + "\n\n"
                                  + show(printed)), ""
        for text in item.get("some", []):
            if not any(text in printed for printed in outputs):
                return Result(False, "output", f"After {len(outputs)} runs, '{text}' never "
                              "appeared."), ""
        first = first or outputs[0]
        seen.append(outputs[0])
    if "differ" in ex.codedex and len(set(seen)) < len(seen):
        return Result(False, "output", ex.codedex["differ"]), ""
    return None, first


def show(printed):
    if not printed.strip():
        return "Your program printed nothing."
    return "Your program printed:\n" + "\n".join(
        "  | " + line for line in runner.cut(printed.rstrip()).split("\n"))


def judge_calls(calls, answers):
    """Compare what each call gave with what it should give."""
    for call, got in zip(calls, answers):
        if "match" in call:
            if not re.search(call["match"], got, re.M):
                if re.search(r"\b(shown|numbers)_\(", call["code"]) and got.strip() == "False":
                    return Result(False, "tests", call["message"])
                return Result(False, "tests", f"{call['code']}\n{call['message']}\n\nIt printed:  "
                              f"{got.strip() or '(nothing)'}")
            continue
        wanted = call.get("gives", call.get("prints"))
        if wanted.endswith("*") and got.startswith(wanted[:-1]):
            continue  # an error, whatever its message
        if got.strip() != wanted.strip():
            verb = "gives" if "gives" in call else "prints"
            return Result(False, "tests", f"{call['code']}\n  should {verb[:-1]}: {wanted}\n"
                          f"  but it {verb}:  {got.strip() or '(nothing)'}")
    if len(answers) < len(calls):
        return Result(False, "tests", "The program ended before the tests finished.")
    return None


def run_java(ex, folder, temporary):
    main = Path(ex.edit).stem
    failure = runner.compile_java(folder / ex.edit, folder, temporary)
    if failure:
        return failure, ""
    if not (temporary / f"{main}.class").is_file():
        return Result(False, "missing", f"{ex.edit} has no class called {main} yet."), ""
    failure, printed = judge(ex, lambda stdin: runner.launch(main, temporary, stdin))
    calls = ex.codedex.get("calls", [])
    if failure or not calls:
        return failure, printed
    lines = ["import java.io.*;", "public class CallsTest {",
             "  static PrintStream real = System.out;",
             "  public static void main(String[] args) throws Exception {"]
    for number, call in enumerate(calls):
        lines += ["    { var kept = new ByteArrayOutputStream();",
                  '      System.setOut(new PrintStream(kept, true, "UTF-8"));',
                  f"      {call['code']};" if "gives" not in call
                  else f"      Object answer = {call['code']}; kept.reset(); System.out.print(answer);",
                  '      real.print(kept.toString("UTF-8") + "%s"); }' % MARK]
    tests = temporary / "CallsTest.java"
    tests.write_text("\n".join([*lines, "  }", "}"]))
    failure = runner.compile_java(tests, folder, temporary, classpath=temporary)
    if failure:
        return failure, ""
    failure, answers = runner.launch("CallsTest", temporary)
    return failure or judge_calls(calls, answers.split(MARK)[:-1]), printed


def run_python(ex, folder, temporary):
    work = temporary / "work"
    shutil.copytree(folder, work, ignore=shutil.ignore_patterns("__pycache__"))
    libraries = LIBRARIES.get(ex.id.partition("/")[0])
    # Loading the libraries for the first time after a restart can take a while.
    limit = LIBRARY_TIMEOUT if libraries else runner.RUN_TIMEOUT
    python = [python_with(libraries), "-B", "-X", "utf8", "-W", "ignore"]
    env = {**os.environ, "MPLBACKEND": "Agg"}

    def launch(stdin, script=ex.edit):
        ran = runner.run_limited([*python, script], stdin, limit, cwd=work, env=env)
        failure = runner.stopped(ran, limit)
        tested = ex.codedex.get("may_fail") and re.search(r"^Ran \d+ test", ran.stderr, re.M)
        if not failure and ran.code != 0 and not tested:
            text = ran.stderr.replace(f"{work}/", "")
            stage = "compile" if re.search(r"^(Syntax|Indentation|Tab)Error", text, re.M) else "crash"
            failure = Result(False, stage, f"Python stopped with an error:\n\n{runner.cut(text)}")
            if "EOFError" in text:
                failure = Result(False, "crash", "The program asked for more input than the task "
                                 "gives it.\n\n" + show(ran.stdout))
        return failure, ran.stdout

    failure, printed = judge(ex, launch)
    calls = ex.codedex.get("calls", [])
    if failure or not calls:
        return failure, printed
    (work / "calls_.json").write_text(json.dumps(calls))
    stdin = (ex.codedex.get("checks") or [{}])[0].get("stdin", "")
    shutil.copyfile(LIB / "python_calls.py", work / "calls_.py")
    ran = runner.run_limited([*python, "calls_.py", ex.edit, MARK], stdin, limit, cwd=work, env=env)
    if (work / "plot.png").is_file():
        shutil.move(work / "plot.png", temporary / "plot.png")
    failure = runner.stopped(ran, limit)
    if failure or ran.code != 0:
        return failure or Result(False, "crash", runner.cut(ran.stderr)), ""
    return judge_calls(calls, ran.stdout.split(MARK)[:-1]), printed


def python_with(modules):
    """A Python that can import the modules: the one in .venv, or the one that is running."""
    if not modules:
        return sys.executable
    own = runner.ROOT / ".venv" / "bin" / "python"
    for python in (own, sys.executable):
        if (python, modules) in FOUND or Path(python).exists() and subprocess.run(
                [str(python), "-c", f"import importlib.util as u, sys; sys.exit(not all(u.find_spec(m) for m "
                 f"in '{modules}'.split(', ')))"], capture_output=True).returncode == 0:
            FOUND.add((python, modules))
            return str(python)
    raise runner.LearnError("This course needs some Python libraries. Install them in this folder with:\n"
                            "  python3 -m venv .venv\n  .venv/bin/pip install -r course/lib/data.txt")


FOUND = set()


def run_csharp(ex, folder, temporary):
    """Compile with the compiler of the SDK itself, which is much faster than a project."""
    root = Path(shutil.which("dotnet")).resolve().parent

    def newest(pattern):
        found = sorted(root.glob(pattern), key=lambda p: [int(n) for n in re.findall(r"\d+", str(p))])
        if not found:
            raise runner.LearnError("This course needs the .NET SDK. Install it with:\n"
                                    "  sudo pacman -S dotnet-sdk")
        return found[-1]

    compiler = newest("sdk/*/Roslyn/bincore/csc.dll")
    library = newest("shared/Microsoft.NETCore.App/*/System.Runtime.dll").parent
    env = {**os.environ, "DOTNET_CLI_TELEMETRY_OPTOUT": "1", "DOTNET_NOLOGO": "1",
           "DOTNET_SYSTEM_GLOBALIZATION_INVARIANT": "1"}
    source = (folder / ex.edit).read_text()

    def build(name, text, *options):
        (temporary / f"{name}.cs").write_text(text)
        (temporary / f"{name}.runtimeconfig.json").write_text(json.dumps({"runtimeOptions": {"framework": {
            "name": "Microsoft.NETCore.App", "version": library.name}}}))
        ran = runner.run_limited(["dotnet", str(compiler), "-nologo", "-nowarn:CS8632,CS0649,CS0169,CS0219",
                                  "-warn:0", *(f"-r:{file}" for file in library.glob("System*.dll")),
                                  f"-out:{temporary}/{name}.dll", *options, str(temporary / f"{name}.cs")],
                                 timeout=runner.COMPILE_TIMEOUT, env=env, cwd=temporary)
        if ran.code == 0:
            return None
        errors = re.sub(rf"(?m)^.*?{name}\.cs\((\d+),\d+\): ", rf"{ex.edit}, line \1: ", ran.stdout)
        return Result(False, "compile", "Your code does not compile yet:\n\n" + runner.cut(errors.strip()
                                                                                          or ran.stderr))

    def launch(stdin, name="Program"):
        ran = runner.run_limited(["dotnet", str(temporary / f"{name}.dll")], stdin, env=env, cwd=temporary)
        failure = runner.stopped(ran)
        if not failure and ran.code != 0:
            text = re.sub(r"(?m)^   at .*\n?", "", ran.stderr)
            failure = Result(False, "crash", f"The program stopped with an error:\n\n{runner.cut(text)}")
        return failure, ran.stdout

    failure = build("Program", source)
    if failure:
        return failure, ""
    failure, printed = judge(ex, launch)
    calls = ex.codedex.get("calls", [])
    if failure or not calls:
        return failure, printed
    if not re.search(r"\bclass Program\b", source):
        return Result(False, "tests", "Keep the name of the class: Program. The tests look for it."), ""
    # The calls go into a second part of the same class, so that they can use its private methods.
    lines = ["partial class Program {", "  static void Calls_() { var real_ = Console.Out;"]
    for call in calls:
        inside = f"Console.Write({call['code']});" if "gives" in call else f"{call['code']};"
        lines.append(f"    {{ var kept_ = new System.IO.StringWriter(); Console.SetOut(kept_); {inside} "
                     f'real_.Write(kept_ + "{MARK}"); }}')
    lines += ["    real_.Flush(); } }", "class CallsTest_ { static void Main() {",
              '    typeof(Program).GetMethod("Calls_", (System.Reflection.BindingFlags) 40).Invoke(null, null); } }']
    text = re.sub(r"\bclass Program\b", "partial class Program", source, count=1)
    failure = build("Calls", "using System.Linq;\n" + text + "\n" + "\n".join(lines), "-main:CallsTest_")
    if failure:
        return Result(False, "compile", "The tests use something your code does not have yet, or has with "
                      "different types.\nCompare the names in the task with yours.\n\n"
                      + failure.message.partition("\n\n")[2]), ""
    failure, answers = launch("", "Calls")
    return failure or judge_calls(calls, answers.split(MARK)[:-1]), printed


def run_react(ex, folder, temporary):
    """Build the app and use it in a browser without a window (course/lib/react/check.js)."""
    place = LIB / "react"
    if not (place / "node_modules" / "react").is_dir():
        raise runner.LearnError("This course needs some JavaScript libraries. Install them in this folder "
                                "with:\n  npm install --prefix course/lib/react --ignore-scripts")
    return tell(["node", str(place / "check.js"), str(folder)], {
        "checks": ex.codedex["page"], "answers": ex.codedex.get("answers", {}),
        "router": ex.codedex.get("router", False)}, temporary, str(temporary / "preview.html"))


def run_game(ex, folder, temporary):
    return tell(["node", str(LIB / "game.js"), str(folder / ex.edit)], {
        "checks": ex.codedex["page"], "sizes": ex.codedex.get("sizes", {}),
        "library": "p5" if ex.id.startswith("cdx_p5js") else "phaser"}, temporary)


def tell(command, request, temporary, *more):
    """Run a script that takes a request in a file and answers with a message and what was logged."""
    (temporary / "request.json").write_text(json.dumps(request))
    ran = runner.run_limited([*command, str(temporary / "request.json"), *more], "")
    failure = runner.stopped(ran)
    if failure:
        return failure, ""
    if ran.code != 0 or not ran.stdout:
        return Result(False, "crash", runner.cut(ran.stderr)), ""
    answer = json.loads(ran.stdout)
    if answer["message"]:
        stage = "compile" if answer["message"].startswith("Your code does not build") else "output"
        return Result(False, stage, answer["message"]), ""
    return None, "\n".join(answer["logged"])


def run_cpp(ex, folder, temporary):
    """Compile and run; the calls get a program of their own that includes the learner's file."""
    source = (folder / ex.edit).resolve()

    def build(path, name):
        ran = runner.run_limited(["g++", "-std=c++20", "-fdiagnostics-color=never", str(path), "-o",
                                  str(temporary / name)], timeout=runner.COMPILE_TIMEOUT)
        if ran.code == 0:
            return None
        errors = ran.stderr.replace(f"{source.parent}/", "")
        return Result(False, "compile", "Your code does not compile yet:\n\n" + runner.cut(errors))

    def launch(stdin, name="program"):
        ran = runner.run_limited([str(temporary / name)], stdin)
        failure = runner.stopped(ran)
        if not failure and ran.code < 0:
            failure = Result(False, "crash", "The program crashed. Did it use a position or an "
                             "address that does not exist?\n\n" + show(ran.stdout))
        elif not failure and ran.code:
            failure = Result(False, "crash", f"The program ended with the error code {ran.code}. A "
                             "program that worked returns 0.\n\n" + show(ran.stdout))
        return failure, ran.stdout

    failure = build(source, "program")
    if failure:
        return failure, ""
    failure, printed = judge(ex, launch)
    calls = ex.codedex.get("calls", [])
    if failure or not calls:
        return failure, printed
    # next_random lets a call decide what rand() gives; printed(f) is what f prints.
    lines = ["#include <cstdlib>", "#include <iostream>", "#include <set>", "#include <sstream>",
             "#include <string>", "int next_random = 0;", "int fake_rand() { return next_random; }",
             "namespace std { using ::fake_rand; }", "#define rand fake_rand",
             f'#include "{source}"', "void learner_main() { main(); }",
             "template <class F> std::string printed(F f) {", "  std::ostringstream kept;",
             "  auto* old = std::cout.rdbuf(kept.rdbuf());", "  f();", "  std::cout.rdbuf(old);",
             "  return kept.str();", "}",
             # A renamed main would need a return, so these run before the real main instead.
             "struct Calls { Calls() {", "  std::cout << std::boolalpha;"]
    for call in calls:
        lines.append(f"  {{ {call['code']}; }}" if "gives" not in call
                     else f"  std::cout << ({call['code']});")
        lines.append(f'  std::cout << "{MARK}";')
    tests = temporary / "calls.cpp"
    tests.write_text("\n".join([*lines, "  std::cout.flush(); std::_Exit(0);", "} } calls_;", ""]))
    failure = build(tests, "calls")
    if failure:
        return Result(False, "compile", "The tests use something your code does not have yet, or has "
                      "with different types.\nCompare the names in the task with yours.\n\n"
                      + failure.message.partition("\n\n")[2]), ""
    failure, answers = launch("", "calls")
    return failure or judge_calls(calls, answers.split(MARK)[:-1]), printed


def script_failure(ran, work, name):
    """What to say when a JavaScript or Lua program did not end well."""
    failure = runner.stopped(ran)
    if failure or ran.code == 0:
        return failure
    text = ran.stderr.replace(f"{work}/", "")
    text = re.sub(r"\n+    at [^\n]*|\n+Node\.js v[^\n]*|\nstack traceback:[\s\S]*", "", text)
    stage = "compile" if re.search(r"^SyntaxError|(expected|unfinished|unexpected symbol).* near ",
                                   text, re.M) else "crash"
    return Result(False, stage, f"{name} stopped with an error:\n\n{runner.cut(text.strip())}")


def run_js(ex, folder, temporary):
    work = temporary / "work"
    shutil.copytree(folder, work, ignore=shutil.ignore_patterns("node_modules"))
    if "requests" in ex.codedex:
        return run_server(ex, work, temporary)

    def launch(stdin, script=ex.edit):
        home = {**os.environ, "HOME": str(work)} if ex.codedex.get("own_home") else None
        ran = runner.run_limited(["node", script], stdin, cwd=work, env=home)
        return script_failure(ran, work, "Node.js"), ran.stdout

    failure, printed = judge(ex, launch)
    calls = ex.codedex.get("calls", [])
    if failure or not calls:
        return failure, printed
    # The calls go into the same file as the code, because const and let stay inside a file.
    (work / "calls_.js").write_text(
        "const log_ = console.log; console.log = () => {};\n" + (work / ex.edit).read_text()
        + "\n;(async () => {\n  const util_ = require('util');\n  let kept_ = [];\n"
        "  await new Promise((done) => setTimeout(done, 60));\n"
        "  console.log = (...parts) => { kept_.push(util_.format(...parts)); };\n"
        f"  for (const call_ of {json.dumps(calls)}) {{\n    kept_ = [];\n    let answer_;\n    try {{\n"
        "      answer_ = await eval(call_.code);\n"
        "      answer_ = 'gives' in call_ ? util_.inspect(answer_, {depth: null, breakLength: Infinity, "
        "compact: true}) : kept_.join('\\n');\n"
        "    } catch (error) {\n      answer_ = 'an error: ' + (error?.name ?? 'rejected') + ': ' "
        "+ (error?.message ?? error);\n    }\n"
        f"    process.stdout.write(answer_ + '{MARK}');\n  }}\n  process.exit(0);\n}})();\n")
    failure, answers = launch("", "calls_.js")
    return failure or judge_calls(calls, answers.split(MARK)[:-1]), printed


def run_server(ex, work, temporary):
    """Start the learner's server on a free port and send it requests."""
    requests, reply = ex.codedex["requests"], temporary / "answers"
    ran = runner.run_limited(["node", "-r", str(LIB / "server.js"), ex.edit], "", cwd=work, env={
        "PATH": "/usr/bin:/bin:/usr/local/bin", "HOME": str(work), "REQUESTS_": json.dumps(requests),
        "ANSWERS_": str(reply)})
    answers = json.loads(reply.read_text()) if reply.exists() else {"port": None, "replies": []}
    failure = script_failure(ran, work, "Node.js")
    if failure:
        return failure, ""
    if answers["port"] is None:
        return Result(False, "output", "The server never started. Did you call server.listen?"), ""
    if answers["port"] != 3000:
        return Result(False, "output", f"The server should listen on port 3000, not {answers['port']}."), ""
    for sent, got in zip(requests, answers["replies"]):
        asked = f"{sent.get('method', 'GET')} {sent.get('path', '/')}" + (
            f"  with the text  {sent['body']}" if sent.get("body") else "")
        for key, name in (("status", "status"), ("type", "content type"), ("text", "answer"),
                          ("logged", "console")):
            if key in sent and not re.search(sent[key], str(got[key]), re.M):
                have = "no answer at all" if key != "logged" and not got["status"] else got[key] or "nothing"
                return Result(False, "output", f"After the request  {asked}\n{sent['message']}\n\n"
                              f"The {name} was: {runner.cut(str(have))}"), ""
    return None, ran.stdout


def run_page(ex, folder, temporary):
    """Load the page in course/lib/page.js and try what the exercise expects of it."""
    request = temporary / "checks.json"
    request.write_text(json.dumps({"checks": ex.codedex["page"], "answers": ex.codedex.get("answers", {})}))
    ran = runner.run_limited(["node", str(LIB / "page.js"), str(folder), str(request)], "")
    failure = runner.stopped(ran)
    if failure:
        return failure, ""
    if ran.code != 0:
        return Result(False, "crash", runner.cut(ran.stderr)), ""
    answer = json.loads(ran.stdout)
    if answer["message"]:
        return Result(False, "output", answer["message"]), ""
    return None, "\n".join(answer["logged"])


def run_lua(ex, folder, temporary):
    work = temporary / "work"
    shutil.copytree(folder, work)

    def launch(stdin, script=ex.edit):
        ran = runner.run_limited(["lua", script], stdin, cwd=work)
        return script_failure(ran, work, "Lua"), ran.stdout

    failure, printed = judge(ex, launch)
    calls = ex.codedex.get("calls", [])
    if failure or not calls:
        return failure, printed
    lines = ["local print_ = print; print = function() end", (work / ex.edit).read_text()]
    for call in calls:
        inside = call["code"] if "gives" not in call else f"io.write(tostring({call['code']}))"
        lines.append(f"print = print_; do local ok_, error_ = pcall(function() {inside} end); "
                     f"if not ok_ then io.write('an error: ', tostring(error_)) end; io.write('{MARK}') end")
    (work / "calls_.lua").write_text("\n".join(lines) + "\n")
    failure, answers = launch("", "calls_.lua")
    return failure or judge_calls(calls, answers.split(MARK)[:-1]), printed


def sandbox(temporary, cwd):
    """The start of a command that can see the system's programs and change only temporary."""
    return ["bwrap", "--unshare-all", "--die-with-parent", "--new-session", "--ro-bind", "/usr", "/usr",
            "--symlink", "usr/bin", "/bin", "--symlink", "usr/bin", "/sbin", "--symlink", "usr/lib", "/lib",
            "--symlink", "usr/lib", "/lib64", "--proc", "/proc", "--dev", "/dev", "--tmpfs", "/tmp",
            "--bind", str(temporary), str(temporary), "--chdir", str(cwd)]


def run_shell(ex, folder, temporary):
    """Run the commands, shut in with a throwaway copy of the practice folders, which is HOME."""
    home = temporary / "home"
    places = LIB / "shell" / ex.codedex.get("place", "empty")
    if places.is_dir():
        shutil.copytree(places, home)
    else:
        home.mkdir()
    shutil.copyfile(folder / ex.edit, temporary / ex.edit)
    where = temporary / "where"
    start = home / ex.codedex.get("start", ".")
    git = "setup" in ex.codedex
    # Addresses on GitHub lead to folders in ~/.github here, and no other protocol is allowed.
    env = {"HOME": str(home), "PATH": "/usr/bin:/bin", "TERM": "xterm", "LANG": "C.UTF-8",
           "GIT_CONFIG_NOSYSTEM": "1", "GIT_ALLOW_PROTOCOL": "file", "GIT_TERMINAL_PROMPT": "0",
           "GIT_EDITOR": "true", "GIT_PAGER": "cat"}
    if git:
        (home / ".gitconfig").write_text(
            "[user]\n\tname = Learner\n\temail = learner@example.com\n[init]\n\tdefaultBranch = main\n"
            "[advice]\n\tdetachedHead = false\n"
            f'[url "{home}/.github/"]\n\tinsteadOf = https://github.com/\n\tinsteadOf = git@github.com:\n')
        made = runner.run_limited([*sandbox(temporary, home), "bash", "-e", "-c", ex.codedex["setup"]],
                                  "", env=env)
        if made.code != 0:
            raise runner.LearnError(f"{ex.id}: {made.stderr}")

    def launch(stdin):
        ran = runner.run_limited(
            [*sandbox(temporary, start), "bash", "-c", "trap 'pwd -P > \"$0\"' EXIT; source \"$1\"",
             str(where), str(temporary / ex.edit)], stdin, env=env)
        failure = runner.stopped(ran)
        if not failure and not where.exists():
            raise runner.LearnError("The practice folder could not be shut off from your own files, so "
                                    "nothing was run.\n" + ran.stderr)
        errors = ran.stderr.replace(f"{temporary}/", "")
        if git:  # Git also reports its progress there
            wrong = re.search(r"^(fatal|error|usage|git:|.*: line \d+:|\w+: )[\s\S]*", errors, re.M)
            errors = wrong.group() if wrong else ""
        if not failure and errors.strip():
            failure = Result(False, "crash", "The command line complained:\n\n" + runner.cut(errors))
        return failure, ran.stdout.replace(str(home), "/home/you")

    failure, printed = judge(ex, launch)
    if failure:
        return failure, ""
    if "ends_in" in ex.codedex:
        reached = Path(where.read_text().strip()) if where.exists() else start
        if reached != (home / ex.codedex["ends_in"]).resolve():
            there = str(reached).replace(str(home.resolve()), "~")
            return Result(False, "output", f"You should finish in ~/{ex.codedex['ends_in']}, but you "
                          f"are in {there}.\n\n{show(printed)}"), ""
    for item in ex.codedex.get("after", []):
        ran = runner.run_limited([*sandbox(temporary, start), "bash", "-c", item["code"]], "", env=env)
        if not re.search(item["pattern"], ran.stdout, re.M):
            return Result(False, "output", item["message"]), ""
    for item in ex.codedex.get("files", []):
        path, wanted = home / item["path"], item["is"]
        if wanted == "gone":
            problem = "should no longer be there" if path.exists() else ""
        elif wanted == "dir":
            problem = "" if path.is_dir() else "should be a folder"
        elif not path.is_file():
            problem = "should be a file"
        else:
            problem = "" if re.search(wanted, path.read_text(errors="replace"), re.M) else "has the wrong text in it"
        if problem:
            return Result(False, "output", f"~/{item['path']} {problem}."), ""
    return None, printed


def run_sql(ex, folder, temporary):
    """Compare what the learner's statements show with what the wanted ones show."""
    setup = "".join((LIB / "sql" / f"{name}.sql").read_text() for name in ex.codedex["tables"])

    def ask(statements):
        request = json.dumps({"setup": setup, "statements": statements,
                              "state": [*ex.codedex.get("state", []), *ex.codedex.get("shows", [])],
                              "writes": "state" in ex.codedex})
        ran = runner.run_limited([sys.executable, "-B", "-X", "utf8", str(LIB / "run_sql.py")], request)
        failure = runner.stopped(ran)
        if failure or ran.code != 0:
            raise runner.LearnError((failure and failure.message) or ran.stderr)
        return json.loads(ran.stdout)

    try:
        mine = ask((folder / ex.edit).read_text(errors="replace"))
    except runner.LearnError as error:
        return Result(False, "timeout", str(error)), ""
    shown = "\n\n".join(table(result) for result in mine["results"])
    if mine["error"]:
        return Result(False, "crash", "The database refused this:\n\n" + mine["error"]), ""
    wanted = ask(";\n".join(ex.codedex.get("wants", [])))
    if wanted["error"]:
        raise runner.LearnError(wanted["error"])
    ordered = ex.codedex.get("ordered", False)
    left = [rows(result, ordered) for result in mine["results"]]
    for number, result in enumerate(wanted["results"], 1):
        if rows(result, ordered) in left:
            left = left[left.index(rows(result, ordered)) + 1:]
            continue
        which = f"Result {number} of {len(wanted['results'])} is" if len(wanted["results"]) > 1 \
            else "The result is"
        return Result(False, "output", f"{which} not there yet. It should have "
                      f"{len(result['rows'])} row(s) and {len(result['columns'])} column(s)."
                      + (" The order of the rows matters." if ordered else "")
                      + f"\n\nYour result:\n\n{shown or '(nothing)'}"), ""
    if "state" in ex.codedex:
        right = ask(ex.codedex["state_after"])
        for query, have, want in zip(ex.codedex["state"], mine["state"], right["state"]):
            if have != want:
                got = have if isinstance(have, str) else table(have)
                return Result(False, "output", f"Afterwards,  {query}  should show:\n\n{table(want)}"
                              f"\n\nbut it shows:\n\n{got}"), ""
    if "shows" in ex.codedex:
        there = mine["state"][-1]
        if not mine["results"] or rows(mine["results"][-1], False) != rows(there, False):
            return Result(False, "output", "The last statement should show the whole table:\n\n"
                          f"{table(there)}\n\nYour results:\n\n{shown or '(nothing)'}"), ""
    return None, shown


def rows(result, ordered):
    lines = [json.dumps(row) for row in result["rows"]]
    return lines if ordered else sorted(lines)


def table(result, limit=12):
    lines = [result["columns"]] + [["NULL" if cell is None else str(cell) for cell in row]
                                   for row in result["rows"][:limit]]
    widths = [min(30, max(len(line[i]) for line in lines)) for i in range(len(lines[0]))]
    text = ["  ".join(cell[:30].ljust(width) for cell, width in zip(line, widths)).rstrip()
            for line in lines]
    text.insert(1, "  ".join("-" * width for width in widths))
    if len(result["rows"]) > limit:
        text.append(f"... {len(result['rows'])} rows in all")
    return "\n".join(text)


# ---------------------------------------------------------------- handing it in


def copy(ex, folder):
    """Put the learner's file on the clipboard. Returns what to tell them."""
    if ex.kind == "quiz":
        return "This one is a quiz, so there is nothing to paste. Press o for the page on Codédex."
    text = (folder / ex.edit).read_text(errors="replace")
    advice = "Paste it over the code in Codédex's editor, then run it there."
    if ex.edit.endswith(".sh"):
        advice = "On Codédex you type these in your own terminal, in your own folders. Read them first."
    elif ex.codedex["seen"] == "none":
        advice = "Codédex's task was not public and may be different: read it before you paste."
    elif ex.codedex.get("given"):
        advice = ("Codédex may give you other starting code. If so, keep theirs and paste only the part "
                  "you wrote.")
    elif ex.edit.endswith(".java"):
        advice = "If the class there has another name than Main, keep that name."
    for command in (["wl-copy"], ["xclip", "-selection", "clipboard"], ["pbcopy"]):
        if shutil.which(command[0]):
            try:
                done = subprocess.run(command, input=text.encode(), stdout=subprocess.DEVNULL,
                                      stderr=subprocess.DEVNULL, timeout=3)
            except subprocess.TimeoutExpired:
                continue
            if done.returncode == 0:
                return "Copied. " + advice
    return "Nothing here can reach the clipboard. Copy the file named above by hand."


def open_page(url):
    if not shutil.which("xdg-open"):
        return "Open this page: " + url
    subprocess.Popen(["xdg-open", url], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                     stderr=subprocess.DEVNULL, start_new_session=True)
    return "Opening " + url
