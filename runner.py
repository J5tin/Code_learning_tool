"""A small rustlings-style exercise runner. Standard library only.

course/      the pristine exercises: exercise.toml, starter, solution, wrong answers, tests
exercises/   the learner's working copies
review/      temporary copies used for spaced review
.learn/      progress and backups

The timed mock exams are in mock.py, and the Codédex tasks in codedex.py.
"""

import argparse
import concurrent.futures
import datetime as dt
import fcntl
import json
import os
import re
import select
import shutil
import signal
import subprocess
import sys
import tempfile
import termios
import textwrap
import threading
import time
import tomllib
import tty
import zipfile
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent
JAVA_VERSION = 25
COMPILE_TIMEOUT = 30
RUN_TIMEOUT = 5
OUTPUT_LIMIT = 64 * 1024
ENGLISH = ["-Duser.language=en", "-Duser.country=US"]  # the checks read javac's messages
REVIEW_DAYS = [1, 3, 7, 14, 30]
REVIEWS_PER_SESSION = 2

COLOUR = sys.stdout.isatty() and "NO_COLOR" not in os.environ


def paint(code, text):
    return f"\033[{code}m{text}\033[0m" if COLOUR else text


def bold(text):
    return paint("1", text)


def dim(text):
    return paint("2", text)


def red(text):
    return paint("31", text)


def green(text):
    return paint("32", text)


def yellow(text):
    return paint("33", text)


class LearnError(Exception):
    """A problem to show the learner without a traceback."""


# ---------------------------------------------------------------- course


@dataclass(frozen=True)
class Exercise:
    id: str
    source: Path
    title: str
    kind: str  # "output", "predict", "test", "verdict" or "quiz"
    main: str  # the class to run; for "test", the test class
    edit: str  # the file the learner changes
    lesson: str
    task: str
    hints: tuple
    links: tuple
    cases: tuple  # dicts with "stdout" and optional "stdin"
    needs: tuple  # dicts with "pattern" and "message": what the source must contain
    starter_fails: str  # the failure the untouched starter must give
    rejects: tuple = ()  # dicts with "code", "error", "message": clients that must not compile
    snippets: tuple = ()  # dicts with "name", "code", "verdict", "why"
    questions: tuple = ()  # dicts with "name", "ask", "answer", "why" and maybe a proof
    codedex: dict = field(default_factory=dict)  # see codedex.py
    lint: str = ""  # javac -Xlint categories that count as errors

    @property
    def starter(self):
        return self.source / "starter"

    @property
    def tests(self):
        return self.source / "tests"

    @property
    def track(self):
        if self.is_assembly:
            return "Assembly"
        if self.is_codedex:
            return codedex.TRACKS[self.id.split("/")[0]]
        return "Java basics" if self.id < "09" else "CS2030S"

    @property
    def is_assembly(self):
        return self.id.startswith("asm")

    @property
    def is_codedex(self):
        return self.id.startswith("cdx_")

    @property
    def solution(self):
        return self.source / "solution"


def load_course(root=ROOT):
    exercises = []
    for path in sorted((root / "course").glob("*/*/exercise.toml")):
        with path.open("rb") as handle:
            data = tomllib.load(handle)
        exercises.append(
            Exercise(
                id=f"{path.parent.parent.name}/{path.parent.name}",
                source=path.parent,
                title=data["title"],
                kind=data["kind"],
                main=data["main"],
                edit=data["edit"],
                lesson=data["lesson"].strip("\n"),
                task=data["task"].strip("\n"),
                hints=tuple(data["hints"]),
                links=tuple(data.get("links", [])),
                cases=tuple(data.get("cases", [])),
                needs=tuple(data.get("needs", [])),
                starter_fails=data["starter_fails"],
                rejects=tuple(data.get("rejects", [])),
                snippets=tuple(data.get("snippets", [])),
                questions=tuple(data.get("questions", [])),
                codedex=data.get("codedex", {}),
                lint=data.get("lint", ""),
            )
        )
    if not exercises:
        raise LearnError("No exercises found in course/.")
    return exercises


def find_exercise(course, name):
    matches = ([ex for ex in course if ex.id == name]
               or [ex for ex in course if name in ex.id and not ex.is_codedex]
               or [ex for ex in course if name in ex.id])
    if len(matches) == 1:
        return matches[0]
    if not matches:
        raise LearnError(f"No exercise matches '{name}'. Try ./learn list")
    raise LearnError(f"'{name}' matches several: " + ", ".join(ex.id for ex in matches))


# ---------------------------------------------------------------- progress


class Progress:
    """Saved as JSON; written to a temporary file first so it cannot be half-written."""

    def __init__(self, root=ROOT):
        self.path = root / ".learn" / "progress.json"
        self.data = {"done": {}, "attempts": {}, "hints": {}, "revealed": []}
        if self.path.exists():
            try:
                self.data.update(json.loads(self.path.read_text()))
            except (ValueError, TypeError) as error:
                raise LearnError(f"Cannot read {self.path}: {error}") from error

    def save(self):
        self.path.parent.mkdir(exist_ok=True)
        temporary = self.path.with_suffix(".tmp")
        temporary.write_text(json.dumps(self.data, indent=2) + "\n")
        temporary.replace(self.path)

    def is_done(self, ex):
        return ex.id in self.data["done"]

    def attempts(self, ex):
        return self.data["attempts"].get(ex.id, 0)

    def add_attempt(self, ex):
        self.data["attempts"][ex.id] = self.attempts(ex) + 1
        self.save()

    def hints_shown(self, ex):
        return self.data["hints"].get(ex.id, 0)

    def show_hint(self, ex):
        self.data["hints"][ex.id] = min(self.hints_shown(ex) + 1, len(ex.hints))
        self.save()

    def reveal(self, ex):
        if ex.id not in self.data["revealed"]:
            self.data["revealed"].append(ex.id)
            self.save()

    def is_revealed(self, ex):
        return ex.id in self.data["revealed"]

    def mark_done(self, ex, today):
        if self.is_done(ex):
            return
        self.data["done"][ex.id] = {
            "date": today.isoformat(),
            "assisted": self.is_revealed(ex),
            "level": 0,
            "due": (today + dt.timedelta(days=REVIEW_DAYS[0])).isoformat(),
        }
        self.save()

    def mark_reviewed(self, ex, today, assisted):
        """Unaided reviews come back less and less often; assisted ones come back tomorrow."""
        entry = self.data["done"][ex.id]
        entry["level"] = 0 if assisted else min(entry["level"] + 1, len(REVIEW_DAYS) - 1)
        entry["assisted"] = assisted
        entry["due"] = (today + dt.timedelta(days=REVIEW_DAYS[entry["level"]])).isoformat()
        self.save()

    def due(self, course, today):
        due = [ex for ex in course if self.is_done(ex)
               and self.data["done"][ex.id]["due"] <= today.isoformat()]
        return sorted(due, key=lambda ex: (not self.data["done"][ex.id]["assisted"],
                                           self.data["done"][ex.id]["due"]))


def lock(root=ROOT):
    """Allow one session at a time, so two terminals cannot overwrite each other's progress."""
    path = root / ".learn" / "lock"
    path.parent.mkdir(exist_ok=True)
    handle = path.open("w")
    try:
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        handle.close()
        raise LearnError("./learn is already running in another terminal.") from None
    return handle


# ---------------------------------------------------------------- Java


def java_tool(name):
    """Find a JDK program, preferring JAVA_HOME, then the Arch JDK 25, then PATH."""
    homes = [os.environ.get("JAVA_HOME"), f"/usr/lib/jvm/java-{JAVA_VERSION}-openjdk"]
    for home in filter(None, homes):
        candidate = Path(home) / "bin" / name
        if candidate.is_file():
            return str(candidate)
    return shutil.which(name)


def require_java():
    javac = java_tool("javac")
    if not javac or not java_tool("java"):
        raise LearnError(
            f"Java {JAVA_VERSION} is not installed. Install it with:\n"
            f"  sudo pacman -S jdk{JAVA_VERSION}-openjdk"
        )
    result = subprocess.run([javac, "-version"], capture_output=True, text=True, timeout=30)
    version = re.search(r"javac (\d+)", result.stdout + result.stderr)
    if not version or int(version.group(1)) < JAVA_VERSION:
        found = version.group(1) if version else "an unknown version"
        raise LearnError(f"Java {JAVA_VERSION} or newer is needed, but {javac} is {found}.")


@dataclass(frozen=True)
class Finished:
    code: int
    stdout: str
    stderr: str
    problem: str = ""  # "timeout" or "flood" when we had to stop it
    size: int = 0  # bytes printed, before any cleaning


def run_limited(command, stdin="", timeout=RUN_TIMEOUT, cwd=None, env=None):
    """Run a program, stopping it if it runs too long or prints far too much."""
    with tempfile.TemporaryFile() as given, tempfile.TemporaryFile() as out, \
            tempfile.TemporaryFile() as err:
        given.write(stdin.encode())
        given.seek(0)
        process = subprocess.Popen(command, stdin=given, stdout=out, stderr=err,
                                   start_new_session=True, cwd=cwd, env=env)
        problem = ""
        deadline = time.monotonic() + timeout
        try:
            while process.poll() is None:
                if time.monotonic() > deadline:
                    problem = "timeout"
                elif max(os.fstat(f.fileno()).st_size for f in (out, err)) > OUTPUT_LIMIT:
                    problem = "flood"
                if problem:
                    break
                time.sleep(0.01)
        finally:
            try:  # the whole group, in case the program started others
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            process.wait()
        if not problem and max(os.fstat(f.fileno()).st_size for f in (out, err)) > OUTPUT_LIMIT:
            problem = "flood"

        def read(handle):
            handle.seek(0)
            return clean(handle.read(OUTPUT_LIMIT).decode(errors="replace"))

        out.seek(0)
        size = len(out.read(OUTPUT_LIMIT))
        return Finished(process.returncode, read(out), read(err), problem, size)


class Compiler:
    """One background javac per thread; see course/lib/CompileServer.java."""

    local = threading.local()

    def __init__(self):
        self.process = subprocess.Popen(
            [java_tool("java"), "-XX:TieredStopAtLevel=1", "-XX:+UseSerialGC", "-Xmx512m", *ENGLISH,
             str(ROOT / "course" / "lib" / "CompileServer.java")],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            start_new_session=True)

    @classmethod
    def run(cls, options, timeout=COMPILE_TIMEOUT):
        """Compile, starting the background compiler if needed."""
        compiler = getattr(cls.local, "compiler", None)
        if compiler is None or compiler.process.poll() is not None:
            compiler = cls.local.compiler = cls()
        try:
            return compiler.request(options, time.monotonic() + timeout)
        except TimeoutError:  # this is also an OSError, so it must come first
            compiler.stop()
            return Finished(1, "", "", "timeout")
        except (OSError, EOFError):
            compiler.stop()
            return Finished(1, "", "The Java compiler stopped unexpectedly. Try saving again.")

    def request(self, options, deadline):
        text = "".join(f"{line}\n" for line in [len(options), *options])
        self.process.stdin.write(text.encode())
        self.process.stdin.flush()
        reply = b""
        while b"\n" not in reply:
            reply += self.receive(deadline)
        header, _, messages = reply.partition(b"\n")
        code, size = map(int, header.split())
        while len(messages) < size:
            messages += self.receive(deadline)
        return Finished(code, "", clean(messages.decode(errors="replace")))

    def receive(self, deadline):
        output = self.process.stdout
        if not select.select([output], [], [], max(0, deadline - time.monotonic()))[0]:
            raise TimeoutError
        data = os.read(output.fileno(), 65536)
        if not data:
            raise EOFError
        return data

    def stop(self):
        self.process.kill()
        self.process.wait()
        self.process.stdin.close()
        self.process.stdout.close()

    @classmethod
    def close(cls):
        """Stop this thread's compiler, if it has one."""
        compiler = getattr(cls.local, "compiler", None)
        if compiler is not None:
            compiler.stop()
            cls.local.compiler = None


def clean(text):
    """Drop control characters so program output cannot disturb the terminal."""
    return re.sub(r"[\x00-\x08\x0b-\x1f\x7f]", "", text.replace("\r\n", "\n"))


# ---------------------------------------------------------------- checking


@dataclass(frozen=True)
class Result:
    ok: bool
    stage: str  # "pass", "missing", "compile", "crash", "timeout", "output", "source",
    # "prediction", "tests", "reject"
    message: str


# Matched against the first error only, since later ones are often knock-on effects.
EXPLANATIONS = [
    (r"^';' expected", "A statement is missing its semicolon ;"),
    (r"^'\{' or ';' expected|^'\{' expected", "An opening brace { is missing."),
    (r"^'\)' or ',' expected",
     "The brackets ( ) were not closed where Java expected. Look for a missing ) or a double "
     'quote inside your text that needs a backslash: \\"'),
    (r"^unclosed string literal", 'Text is missing its closing double quote "'),
    (r"^illegal escape character", "A backslash inside quotes must be written twice: \\\\"),
    (r"^package \S+ does not exist",
     "Java does not know the name before the last dot. Check spelling and capitals."),
    (r"^cannot find symbol", "Java does not know a name you used. Check spelling and capitals."),
    (r"^reached end of file while parsing", "A closing brace } is missing."),
    (r"^class, interface, .*expected",
     "Something is outside the class. Look for an extra or misplaced brace."),
]


def explain(errors):
    first = re.search(r"error: (.*)", errors)
    if first:
        for pattern, explanation in EXPLANATIONS:
            if re.search(pattern, first.group(1)):
                return explanation
    return ""


def shorten(line, limit=200):
    if not line:
        return "(empty line)"
    return line if len(line) <= limit else line[:limit] + f"... ({len(line)} characters)"


def without_comments(source, assembly=False):
    """Remove comments but keep quoted text, which may contain // itself."""
    if assembly:
        source = re.sub(r'("(?:\\.|[^"\\\n])*")|#[^\n]*',
                        lambda match: match.group(1) or " ", source)
    pattern = r'("(?:\\.|[^"\\\n])*")|//[^\n]*|/\*.*?\*/'
    return re.sub(pattern, lambda match: match.group(1) or " ", source, flags=re.S)


def explained(name, answer, why):
    """An answer with its reason, wrapped to a comfortable width."""
    return textwrap.fill(f"{name}: {answer}. {why}", 88, subsequent_indent="   ",
                         break_long_words=False, break_on_hyphens=False)


def lines_of(text):
    """Split output into lines, ignoring trailing spaces and blank lines at the end."""
    return [line.rstrip() for line in text.rstrip().split("\n")]


def compare_output(expected, got):
    want, have = lines_of(expected), lines_of(got)
    if want == have:
        return ""
    if have == [""]:
        return "Your program printed nothing."
    index = next((i for i, (a, b) in enumerate(zip(want, have)) if a != b),
                 min(len(want), len(have)))
    message = [f"First difference is on line {index + 1}:"]
    message.append("  expected: " + (shorten(want[index]) if index < len(want) else "(no more lines)"))
    message.append("  got:      " + (shorten(have[index]) if index < len(have) else "(no more lines)"))
    message += ["", "Your program printed:"]
    message += ["  | " + (shorten(line) if line else "") for line in have[:20]]
    if len(have) > 20:
        message.append(f"  | ... and {len(have) - 20} more lines")
    return "\n".join(message)


def compile_java(main_file, sources, classes, lint="", classpath=None):
    """Compile one file and whatever it uses. Returns a failed Result, or None."""
    options = ["--release", str(JAVA_VERSION), "-encoding", "UTF-8",
               "-implicit:class", "-sourcepath", str(sources), "-d", str(classes)]
    if lint:
        options += [f"-Xlint:{lint}", "-Werror"]
    if classpath:
        options += ["-cp", str(classpath)]
    built = Compiler.run(options + [str(main_file)])
    if built.problem:
        return Result(False, "timeout", "The compiler took too long. Try saving again.")
    if built.code == 0:
        return None
    errors = (built.stdout + built.stderr).replace(f"{sources}/", "").strip()
    note = explain(errors)
    if re.match(r"\w+Test\.java:.*error: ", errors):
        note = ("The tests use something your code does not have yet, or has with different "
                "types.\nCompare the names and types in the task with yours.")
    return Result(False, "compile", "Your code does not compile yet:\n\n" + errors
                  + (f"\n\nIn plain English: {note}" if note else ""))


def launch(main, classes, stdin=""):
    """Run a compiled class. Returns (failed Result or None, what it printed)."""
    ran = run_limited(
        [java_tool("java"), "-XX:TieredStopAtLevel=1", "-XX:+UseSerialGC",
         "-Dstdout.encoding=UTF-8", "-Dstderr.encoding=UTF-8", "-Dstdin.encoding=UTF-8",
         "-Djava.util.concurrent.ForkJoinPool.common.parallelism=4", *ENGLISH,
         "-cp", str(classes), main], stdin=stdin)
    failure = stopped(ran)
    if failure:
        return failure, ran.stdout
    if ran.code != 0:
        return Result(False, "crash", "Your program compiled but crashed:\n\n"
                      + cut(ran.stderr)), ran.stdout
    return None, ran.stdout


def stopped(ran, limit=None):
    """The failure for a program we had to stop, or None."""
    if ran.problem == "timeout":
        return Result(False, "timeout", f"Your program was still running after {limit or RUN_TIMEOUT} "
                      "seconds, so it was stopped.")
    if ran.problem == "flood":
        return Result(False, "timeout", "Your program printed far too much, "
                      "so it was stopped. Is there an endless loop, or one very long text?")
    return None


def cut(text, limit=20):
    lines = [shorten(line) if line else "" for line in text.strip().split("\n")]
    extra = [f"... and {len(lines) - limit} more lines"] if len(lines) > limit else []
    return "\n".join(lines[:limit] + extra)


def run_program(ex, folder):
    """Compile and run every case. Returns (failure or None, list of outputs)."""
    if ex.is_assembly:
        return run_assembly(ex, folder)
    main_file = folder / f"{ex.main}.java"
    if not main_file.is_file():
        return Result(False, "missing", f"Cannot find {main_file.name}."), []
    with tempfile.TemporaryDirectory(prefix="learn-") as classes:
        failure = compile_java(main_file, folder, classes)
        if failure:
            return failure, []
        if not (Path(classes) / f"{ex.main}.class").is_file():
            return Result(False, "missing", f"{main_file.name} has no class called {ex.main} yet."), []
        outputs = []
        for case in ex.cases:
            failure, printed = launch(ex.main, classes, case.get("stdin", ""))
            if failure:
                return failure, outputs
            outputs.append(printed)
        return None, outputs


SIGNALS = {
    signal.SIGSEGV: "The program touched memory it may not use (segmentation fault).\nCommon causes: "
    "a wrong address, an unbalanced push or pop, or running on\npast the last instruction because "
    "nothing ended the program.",
    signal.SIGFPE: "A division went wrong: dividing by zero, or rdx was not set up before div.",
    signal.SIGILL: "The processor reached bytes that are not an instruction.\nDid the program run on "
    "into its data?",
    signal.SIGTRAP: "The program stopped at a breakpoint instruction (int3).",
}


def build_assembly(sources, program):
    """Assemble and link with gcc; C files bring in the C library. Returns a failed Result or None."""
    options = ["-g", "-no-pie", "-z", "noexecstack", "-masm=intel"]
    if not any(path.suffix == ".c" for path in sources):
        options += ["-nostdlib", "-static"]
    built = run_limited(["gcc", *options, "-I", str(ROOT / "course" / "lib"), "-o", str(program),
                         *map(str, sources)], timeout=COMPILE_TIMEOUT)
    if "cannot find entry symbol _start" in built.stderr:
        return Result(False, "compile", "There is no _start label yet. A program begins at _start,"
                      " and needs .globl _start.")
    if built.code == 0 and not built.problem:
        return None
    errors = built.stderr
    for path in sources:
        errors = errors.replace(f"{path.parent}/", "")
    errors = "\n".join(line for line in errors.split("\n") if "Assembler messages" not in line
                       and "collect2: error" not in line)
    errors = re.sub(r"/\S*/ld: ", "", re.sub(r"/tmp/\S+\.o:", "", errors))
    return Result(False, "compile", "Your code does not assemble yet:\n\n" + cut(errors))


def launch_assembly(program, stdin=""):
    """Run it. Returns (failed Result or None, what it printed, exit code, bytes)."""
    ran = run_limited([str(program)], stdin=stdin)
    failure = stopped(ran)
    if failure is None and ran.code < 0:
        reason = SIGNALS.get(-ran.code, f"It was stopped by signal {-ran.code}.")
        failure = Result(False, "crash", "Your program crashed.\n" + reason)
    return failure, ran.stdout, ran.code, ran.size


def run_assembly(ex, folder):
    """Build everything in the folder and run every case, checking the exit code too."""
    sources = [folder / ex.main, *sorted(folder.glob("*.c"))]
    if not sources[0].is_file():
        return Result(False, "missing", f"Cannot find {ex.main}."), []
    with tempfile.TemporaryDirectory(prefix="learn-") as temporary:
        program = Path(temporary) / "program"
        failure = build_assembly(sources, program)
        outputs = []
        for case in () if failure else ex.cases:
            failure, printed, code, size = launch_assembly(program, case.get("stdin", ""))
            if failure:
                break
            if code != case.get("exit", 0):
                failure = Result(False, "output", f"The exit code should be {case.get('exit', 0)}, "
                                 f"but it was {code}.")
                break
            wanted = len(case["stdout"].encode())
            if not compare_output(case["stdout"], printed) and size != wanted:
                failure = Result(False, "output", f"The text is right, but {wanted} bytes were "
                                 f"expected and your program wrote {size}.\nCheck the length: "
                                 "a line ending is a byte too.")
                break
            outputs.append(printed)
        return failure, outputs


def failed_checks(printed):
    """The message for a test program that reported wrong answers, or None."""
    lines = printed.strip().split("\n")
    if not lines[-1].endswith("checks failed."):
        return None
    at = next((i for i, line in enumerate(lines) if line.startswith("WRONG")), 0)
    return Result(False, "tests", cut("\n".join([lines[-1], "", *lines[at:-1]])))


def check_assembly(ex, folder):
    """Link the learner's functions with the pristine C tests and run them."""
    if not (folder / ex.edit).is_file():
        return Result(False, "missing", f"Cannot find {ex.edit}.")
    with tempfile.TemporaryDirectory(prefix="learn-") as temporary:
        program = Path(temporary) / "program"
        helper = ROOT / "course" / "lib" / "check.s"
        failure = build_assembly([folder / ex.edit, *ex.tests.glob("*.c"), helper], program)
        if failure:
            return failure
        failure, printed, _, _ = launch_assembly(program)
        last = printed.strip().split("\n")[-1]
        failure = failure or failed_checks(printed)
        if failure:
            return failure
        if not re.fullmatch(r"All \d+ checks passed\.", last):
            return Result(False, "tests", "The program ended before the tests finished.")
        return Result(True, "pass", last)


def check_tests(ex, folder):
    """Run the pristine tests against the learner's classes, then the forbidden clients."""
    if not (folder / ex.edit).is_file():
        return Result(False, "missing", f"Cannot find {ex.edit}.")
    with tempfile.TemporaryDirectory(prefix="learn-") as temporary:
        sources, classes = Path(temporary) / "src", Path(temporary) / "classes"
        sources.mkdir()
        classes.mkdir()
        given = [ROOT / "course" / "lib" / "Check.java", *ex.tests.glob("*.java")]
        for path in [*folder.glob("*.java"), *given]:  # given files win over edited copies
            shutil.copyfile(path, sources / path.name)
        failure = compile_java(sources / f"{ex.main}.java", sources, classes, ex.lint)
        if failure:
            return failure
        failure, printed = launch(ex.main, classes)
        lines = printed.strip().split("\n")
        if failure:
            return failed_checks(printed) if failure.stage == "crash" and failed_checks(printed) \
                else failure
        if not re.fullmatch(r"All \d+ checks passed\.", lines[-1]):
            return Result(False, "tests", "The program ended before the tests finished.")
        for number, reject in enumerate(ex.rejects):
            client = Path(temporary) / f"client{number}"
            client.mkdir()
            (client / "Client.java").write_text(reject["code"])
            failure = compile_java(client / "Client.java", client, client, classpath=classes)
            if failure is None:
                return Result(False, "reject", "The tests pass, but this should not compile, "
                              f"and it does:\n\n{reject['code'].strip()}\n\n{reject['message']}")
            if not re.search(reject["error"], failure.message):
                return Result(False, "reject", f"{reject['message']}\n\nThis client was refused "
                              "for the wrong reason:\n\n" + failure.message.partition("\n\n")[2])
        return Result(True, "pass", lines[-1])


VERDICTS = ("ok", "error", "crash")


def check_verdicts(ex, folder):
    """Compare the learner's ok/error/crash answers without saying which are wrong."""
    try:
        text = (folder / ex.edit).read_text(errors="replace")
    except FileNotFoundError:
        return Result(False, "missing", f"Cannot find {ex.edit}.")
    answers = {name.upper(): answer.lower() for name, answer
               in re.findall(r"^\s*(\w+)\s*:[ \t]*(\w+)", text, flags=re.M)}
    blank = [item["name"] for item in ex.snippets if answers.get(item["name"]) not in VERDICTS]
    if blank:
        return Result(False, "missing", "Answer ok, error or crash for: " + ", ".join(blank))
    wrong = sum(answers[item["name"]] != item["verdict"] for item in ex.snippets)
    if wrong:
        return Result(False, "prediction", f"{len(ex.snippets) - wrong} of {len(ex.snippets)} "
                      "are right. Work out why for each one before you change it.")
    reasons = [explained(item["name"], item["verdict"], item["why"]) for item in ex.snippets]
    return Result(True, "pass", "All right. Here is why:\n" + "\n".join(reasons))


def snippet_verdict(ex, item, folder):
    """What really happens to a snippet; used to verify the answers."""
    with tempfile.TemporaryDirectory(prefix="learn-") as temporary:
        client = Path(temporary) / "Client.java"
        for path in folder.glob("*.java"):
            shutil.copyfile(path, client.with_name(path.name))
        body = item["code"]
        client.write_text("import java.util.*;\nclass Client {\n" + (
            body if item.get("member") else
            "public static void main(String[] args) throws Exception {\n" + body + "\n}")
            + "\n}\n")
        failure = compile_java(client, client.parent, temporary)
        if failure:
            return "error" if "error: " in failure.message else failure.stage
        if item.get("member"):
            return "ok"
        failure, _ = launch("Client", temporary)
        return failure.stage if failure else "ok"


def tidy(answer):
    """Ignore spacing and a final semicolon, and accept java.lang.Integer for Integer."""
    return re.sub(r"\s+", "", answer).rstrip(";").replace("java.lang.", "")


def chosen(answer):
    """The letters of a multiple-choice answer, which may come in any order and style."""
    return set(re.sub(r"[\s,().]", "", answer).upper())


def read_answers(path):
    text = path.read_text(errors="replace")
    return {name: answer.strip() for name, answer
            in re.findall(r"^Answer (\w+):[ \t]*(.*)$", text, flags=re.M)}


def is_right(item, answer):
    if item.get("choose"):
        return chosen(answer) == chosen(item["answer"])
    return tidy(answer) in [tidy(option) for option in (item["answer"], *item.get("also", []))]


def check_quiz(ex, folder):
    """Compare short answers, saying which are wrong but not why."""
    try:
        answers = read_answers(folder / ex.edit)
    except FileNotFoundError:
        return Result(False, "missing", f"Cannot find {ex.edit}.")
    blank = [item["name"] for item in ex.questions if not answers.get(item["name"])]
    if blank:
        return Result(False, "missing", "Still to answer: " + ", ".join(blank))
    wrong = [item["name"] for item in ex.questions if not is_right(item, answers[item["name"]])]
    if wrong:
        return Result(False, "prediction", f"{len(ex.questions) - len(wrong)} of "
                      f"{len(ex.questions)} are right. Look again at: " + ", ".join(wrong))
    return Result(True, "pass", "All right. Here is why:\n" + "\n".join(
        explained(item["name"], item["answer"], item["why"]) for item in ex.questions))


PROOF_IMPORTS = "".join(f"import java.util.{name}*;\n" for name in
                        ("", "function.", "stream.", "concurrent."))


def prove(item):
    """Work out a quiz answer by compiling and running real Java; None if it has no proof."""
    declarations, _, body = item.get("proof", "").partition("\n%%\n")
    if not body:
        return None

    def attempt(code):
        with tempfile.TemporaryDirectory(prefix="learn-") as temporary:
            source = Path(temporary) / "Proof.java"
            source.write_text(f"{PROOF_IMPORTS}{declarations}\nclass Proof {{\n  public static void "
                              f"main(String[] args) throws Exception {{\n{code}\n  }}\n}}\n")
            failure = compile_java(source, source.parent, temporary)
            if failure or item["by"] == "compiles":
                return failure, ""
            return launch("Proof", temporary)

    if item["by"] == "prints":
        failure, printed = attempt(body)
        return failure.message if failure else printed.strip()
    options = re.findall(r"^([A-H]): (.*(?:\n(?![A-H]: ).*)*)", body, flags=re.M)
    return "".join(letter for letter, code in options if attempt(code)[0] is None) or "X"


def check_prediction(ex, folder):
    """Say which lines are wrong without giving the answer away."""
    try:
        text = (folder / ex.edit).read_text(errors="replace")
    except FileNotFoundError:
        return Result(False, "missing", f"Cannot find {ex.edit}.")
    have = [line.rstrip() for line in text.split("\n") if not line.startswith("#")]
    have = lines_of("\n".join(have).strip("\n"))
    if have == [""]:
        return Result(False, "missing", f"Write your prediction in {ex.edit}, then save.")
    want = lines_of(ex.cases[0]["stdout"])
    wrong = [str(i + 1) for i, line in enumerate(have) if i >= len(want) or line != want[i]]
    if wrong:
        return Result(False, "prediction", "Not right yet. Check line "
                      + ", ".join(wrong) + " of your prediction.")
    if len(have) < len(want):
        return Result(False, "prediction", "Right so far, but the program prints more than that.")
    return Result(True, "pass", "Your prediction matches exactly.")


def check(ex, folder):
    if ex.is_codedex:
        return codedex.check(ex, folder)
    if ex.kind == "predict":
        return check_prediction(ex, folder)
    if ex.kind == "verdict":
        return check_verdicts(ex, folder)
    if ex.kind == "quiz":
        return check_quiz(ex, folder)
    if ex.kind == "test":
        result = check_assembly(ex, folder) if ex.is_assembly else check_tests(ex, folder)
        return check_source(ex, folder) if result.ok and ex.needs else result
    failure, outputs = run_program(ex, folder)
    if failure:
        return failure
    for case, got in zip(ex.cases, outputs):
        difference = compare_output(case["stdout"], got)
        if difference:
            given = case.get("stdin", "")
            shown = f"With this input:\n{given}\n" if given else ""
            return Result(False, "output", shown + difference)
    return check_source(ex, folder)


def check_shape(rule, path):
    """What breaks a rule about how Java is written, or ""; see Shape in CompileServer.java."""
    return Compiler.run(["--shape", rule, str(path)]).stderr.strip()


def check_source(ex, folder):
    """Check what the source must, or must not, contain."""
    try:
        source = without_comments((folder / ex.edit).read_text(errors="replace"),
                                  ex.is_assembly)
        source = source.lower() if ex.is_assembly else source  # MOV and mov are the same
    except FileNotFoundError:
        return Result(False, "missing", f"Cannot find {ex.edit}.")
    for need in ex.needs:
        if "shape" in need:
            problems = check_shape(need["shape"], folder / ex.edit)
            if problems:
                return Result(False, "source", f"{need['message']}\n\n{problems}")
        elif bool(re.search(need["pattern"], source)) == need.get("absent", False):
            return Result(False, "source", need["message"])
    return Result(True, "pass", "All checks passed.")


# ---------------------------------------------------------------- course style


STYLE_PLACE = "CS2030S/pe2-cheatsheet/past-year/pe2-pyp/"
STYLE_FILES = {"checkstyle.jar": "pa2b/checkstyle.jar", "checkstyle.xml": "pa2c/checkstyle.xml"}


def style_tools(root=ROOT):
    """Unpack the course's Checkstyle and its rules from the zip, once."""
    folder = root / ".learn" / "style"
    if not all((folder / name).is_file() for name in STYLE_FILES):
        try:
            with zipfile.ZipFile(root / "CS2030S.zip") as archive:
                folder.mkdir(parents=True, exist_ok=True)
                for name, member in STYLE_FILES.items():
                    temporary = folder / f"{name}.tmp"
                    temporary.write_bytes(archive.read(STYLE_PLACE + member))
                    temporary.replace(folder / name)
        except (OSError, KeyError, zipfile.BadZipFile) as error:
            raise LearnError("The style check needs CS2030S.zip in this folder, "
                             f"which holds the course's rules. ({error})") from error
    return folder


def check_exercise_style(path):
    """Exercises keep several classes in one file on purpose, so those rules do not apply."""
    return [item for item in check_style([path])
            if item[2] not in ("OneTopLevelClass", "OuterTypeFilename")]


def check_style(files, root=ROOT):
    """Run the course's style rules. Returns a list of (where, problem, rule)."""
    if not files:
        return []
    tools = style_tools(root)
    ran = run_limited([java_tool("java"), "-XX:TieredStopAtLevel=1", "-XX:+UseSerialGC", *ENGLISH,
                       "-jar", str(tools / "checkstyle.jar"), "-c", str(tools / "checkstyle.xml"),
                       *map(str, files)], timeout=COMPILE_TIMEOUT)
    found = re.findall(r"^\[\w+\] .*?([^/\n]+\.java:\d+)(?::\d+)?: (.*) \[(\w+)\]$", ran.stdout, flags=re.M)
    if ran.problem or "Audit done." not in ran.stdout or "Exception" in ran.stderr:
        raise LearnError("The style checker could not read all the code. Does it compile?")
    return found


def describe_style(found):
    if not found:
        return green("✓") + " No style problems."
    lines = [f"{where}  {problem}" for where, problem, _ in found[:15]]
    more = [f"... and {len(found) - 15} more"] if len(found) > 15 else []
    return "\n".join([f"Style problems: {len(found)}", *lines, *more])


# ---------------------------------------------------------------- working copies


def prepare(ex, base):
    """Copy the starter in, without ever overwriting the learner's files."""
    folder = base / ex.id
    folder.mkdir(parents=True, exist_ok=True)
    for source in [*ex.starter.iterdir(), *ex.tests.glob("*")]:
        if not (folder / source.name).exists():
            shutil.copyfile(source, folder / source.name)
    return folder


def back_up(ex, base, root=ROOT):
    """Move the working copy into .learn/backups and return where it went."""
    folder = base / ex.id
    if not folder.exists():
        return None
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    target = root / ".learn" / "backups" / f"{ex.id.replace('/', '-')}-{stamp}"
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(folder, target)
    return target


def is_attempt(ex, folder):
    """Has the learner changed the file? A missing file does not count."""
    try:
        return (folder / ex.edit).read_bytes() != (ex.starter / ex.edit).read_bytes()
    except FileNotFoundError:
        return False


def snapshot(folder):
    """A cheap fingerprint of the folder; editors may replace files, so tolerate gaps."""
    state = []
    for pattern in ("*.java", "*.txt", "*.s", "*.cpp", "*.py", "*.sql", "*.sh", "*.js", "*.html",
                    "*.css", "*.lua", "*.cs"):
        for path in sorted(folder.glob(pattern)):
            try:
                info = path.stat()
            except FileNotFoundError:
                continue
            state.append((path.name, info.st_ino, info.st_mtime_ns, info.st_size))
    return state


# ---------------------------------------------------------------- the watch screen


class Keys:
    """Read single key presses, restoring the terminal afterwards."""

    def __enter__(self):
        self.fd = sys.stdin.fileno()
        self.waiting = []
        self.saved = termios.tcgetattr(self.fd)
        tty.setcbreak(self.fd)
        return self

    def __exit__(self, *_):
        termios.tcsetattr(self.fd, termios.TCSADRAIN, self.saved)

    def read(self, timeout=None):
        """Return the next key, "" for arrows and the like, or None if time runs out."""
        if self.waiting:
            return self.waiting.pop(0)
        if not select.select([self.fd], [], [], timeout)[0]:
            return None
        data = os.read(self.fd, 32)
        if not data:
            raise EOFError
        if data.startswith(b"\x1b"):
            return ""
        self.waiting = list(data.decode(errors="ignore").lower())
        return self.waiting.pop(0) if self.waiting else ""

    def forget(self):
        """Drop keys pressed earlier, so they cannot answer a question not yet shown."""
        self.waiting = []
        termios.tcflush(self.fd, termios.TCIFLUSH)


class Session:
    """Works through a queue of exercises, re-checking whenever a file is saved."""

    def __init__(self, course, progress, base, queue, reviewing=False):
        self.course = course
        self.progress = progress
        self.base = base
        self.root = base.parent
        self.queue = queue
        self.reviewing = reviewing
        self.notice = ""
        self.result = None
        self.passed = False
        self.show_solution = False
        self.assisted = False
        self.scored = False
        self.hints = 0

    def open(self, ex):
        self.ex = ex
        self.folder = prepare(ex, self.base)
        self.passed = not self.reviewing and self.progress.is_done(ex)
        self.show_solution = False
        self.assisted = False
        self.scored = False
        self.hints = 0 if self.reviewing else self.progress.hints_shown(ex)
        self.attempted = False
        self.notice = ""
        self.recheck()

    def recheck(self):
        print(dim("\n Checking..."), flush=True)
        while True:
            self.seen = snapshot(self.folder)
            self.result = check(self.ex, self.folder)
            if snapshot(self.folder) == self.seen:
                break  # otherwise the file was saved during the check: look again
        if self.result.ok:
            if self.reviewing:
                if not self.scored and not self.assisted:
                    self.progress.mark_reviewed(self.ex, dt.date.today(), assisted=False)
                self.scored = True
            else:
                self.progress.mark_done(self.ex, dt.date.today())
            self.passed = True
        else:
            # Finished exercises can be left at any time; a review must be passing.
            self.passed = not self.reviewing and self.progress.is_done(self.ex)
            if is_attempt(self.ex, self.folder):
                self.attempted = True
                if not self.reviewing:
                    self.progress.add_attempt(self.ex)
        self.draw()

    def draw(self):
        ex = self.ex
        if COLOUR:
            print("\033[2J\033[3J\033[H", end="")
        if self.reviewing:
            print(bold(" Review: write it again from memory") + f"   {len(self.queue)} to go")
        else:
            track = [item for item in self.course if item.track == ex.track]
            done = sum(self.progress.is_done(item) for item in track)
            filled = 20 * done // len(track)
            print(bold(f" {ex.track}") + f"  [{'#' * filled}{'-' * (20 - filled)}]"
                  f"  {done}/{len(track)}")
        print(dim(f" {ex.id}") + "\n\n" + bold(f" {ex.title}") + "\n")
        print(indent(ex.lesson) + "\n\n" + bold(" Your task"))
        print(indent(ex.task) + "\n")
        print(" Edit: " + bold(os.path.relpath(self.folder / ex.edit)) + "\n")
        for number, hint in enumerate(ex.hints[:self.hints], 1):
            width = min(shutil.get_terminal_size().columns - 1, 90)
            text = textwrap.fill(hint, width, initial_indent=" " * 9, subsequent_indent=" " * 9,
                                 break_long_words=False, break_on_hyphens=False)
            print(yellow(f" Hint {number}: ") + text.lstrip())
        if self.hints:
            print()
        if self.result.ok:
            print(green(" ✓ " + self.result.message))
        else:
            print(red(" ✗ ") + indent(self.result.message).lstrip())
        if self.show_solution or self.result.ok:
            print("\n" + bold(" One possible solution"))
            print(indent((ex.solution / ex.edit).read_text().rstrip(), "   "))
        if ex.is_codedex:
            print("\n Codédex: " + ex.links[0])
            note = codedex.NOTES[ex.codedex["seen"]]
            if note:
                print(dim(textwrap.fill(note, 88, initial_indent=" ", subsequent_indent=" ")))
        elif self.result.ok and ex.links:
            print("\n Practise the same topic:")
            for link in ex.links:
                print("   " + link)
        if self.notice:
            print("\n " + yellow(self.notice))
        options = ["[h] hint", "[s] solution", "[l] list", "[r] reset", "[q] quit"]
        if ex.edit.endswith(".java"):
            options.insert(3, "[c] style")
        if ex.is_codedex:
            options.insert(0, "[o] open Codédex")
            if self.result.ok:
                options.insert(0, green("[y] copy my code"))
        if self.passed:
            options.insert(0, green("[n] next"))
        print("\n " + "   ".join(options), flush=True)

    def say(self, text):
        self.notice = text
        self.draw()

    def hint(self):
        if self.hints >= len(self.ex.hints):
            self.say("That was the last hint. Press s to see a solution.")
            return
        self.hints += 1
        if not self.reviewing:
            self.progress.show_hint(self.ex)
        self.say("")

    def solution(self):
        tried = self.attempted or (not self.reviewing and self.progress.attempts(self.ex))
        if not (tried or self.passed):
            self.say("Have a go first: change the file and save it once.")
            return
        if not self.passed:
            if not self.reviewing:
                self.progress.reveal(self.ex)
            elif not self.assisted:  # record it now, in case they quit before passing
                self.progress.mark_reviewed(self.ex, dt.date.today(), assisted=True)
            self.assisted = True
        self.show_solution = True
        self.say("" if self.passed else "This one will come back for review tomorrow.")

    def style(self):
        if not self.ex.edit.endswith(".java"):
            return
        print(dim("\n Checking style..."), flush=True)
        try:
            self.say(indent(describe_style(check_exercise_style(self.folder / self.ex.edit))).lstrip())
        except LearnError as error:
            self.say(str(error))

    def copy(self):
        if not self.ex.is_codedex:
            return
        if not self.result.ok:
            self.say("Not yet: get this one passing first.")
            return
        self.say(codedex.copy(self.ex, self.folder))

    def reset(self, keys):
        keys.forget()
        self.say("Start this exercise again? Your version will be backed up. [y/N]")
        if keys.read() != "y":
            self.say("Nothing was changed.")
            return
        saved = back_up(self.ex, self.base, self.root)
        prepare(self.ex, self.base)
        self.show_solution = False
        self.recheck()
        if saved:
            self.say(f"Your old version is in {os.path.relpath(saved)}")

    def list(self, keys):
        if COLOUR:
            print("\033[2J\033[3J\033[H", end="")
        print_list(self.course, self.progress, self.ex)
        print("\n Press any key to go back.", flush=True)
        keys.read()
        self.draw()

    def next(self):
        """Move on. Returns False when there is nothing left."""
        if self.reviewing:
            back_up(self.ex, self.base, self.root)
            self.queue.pop(0)
        else:
            later = self.queue[self.queue.index(self.ex) + 1:]
            unfinished = [ex for ex in self.queue if not self.progress.is_done(ex)]
            self.queue_next = next((ex for ex in later if ex in unfinished),
                                   unfinished[0] if unfinished else None)
            if self.queue_next is None:
                return False
            self.open(self.queue_next)
            return True
        if not self.queue:
            return False
        self.open(self.queue[0])
        return True

    def run(self, start):
        with Keys() as keys:
            self.open(start)
            while True:
                key = keys.read(0.2)
                if key == "q":
                    return
                if snapshot(self.folder) != self.seen:  # before keys, so n cannot skip a save
                    time.sleep(0.1)  # let the editor finish writing
                    self.notice = ""
                    self.recheck()
                if key == "h":
                    self.hint()
                elif key == "s":
                    self.solution()
                elif key == "c":
                    self.style()
                elif key == "y":
                    self.copy()
                elif key == "o" and self.ex.is_codedex:
                    self.say(codedex.open_page(self.ex.links[0]))
                elif key == "r":
                    self.reset(keys)
                elif key == "l":
                    self.list(keys)
                elif key == "n":
                    if not self.passed:
                        self.say("Not yet: get this one passing first.")
                    elif not self.next():
                        print("\n" + green(" All done for now. Well done!"))
                        return


def indent(text, prefix=" "):
    return "\n".join((prefix + line).rstrip() for line in text.split("\n"))


def print_list(course, progress, current=None):
    """Show everything, or just the current stage in full when working on one."""
    stage = None
    for ex in course:
        if ex.id.split("/")[0] != stage:
            stage = ex.id.split("/")[0]
            members = [item for item in course if item.id.split("/")[0] == stage]
            done = sum(progress.is_done(item) for item in members)
            print("\n" + bold(f" {stage}") + f"  {done}/{len(members)}")
        if current and current.id.split("/")[0] != stage:
            continue
        mark = green("✓") if progress.is_done(ex) else "·"
        note = ""
        if progress.is_done(ex) and progress.data["done"][ex.id]["assisted"]:
            note = dim(" (with help)")
        print(f"  {mark} {ex.id.split('/')[1]:<24} {ex.title}{note}"
              + (yellow("  <- you are here") if ex == current else ""))


# ---------------------------------------------------------------- verify


def unproved(questions):
    """Quiz answers that real Java disagrees with."""
    proofs = [(item, prove(item)) for item in questions]
    return [f"question {item['name']} should be '{proof}', not '{item['answer']}'"
            for item, proof in proofs if proof is not None and not is_right(item, proof)]


def verify_one(ex):
    """Return the problems with one exercise's own materials."""
    problems = []

    def outcome(folder):
        with tempfile.TemporaryDirectory(prefix="learn-verify-") as temporary:
            work = Path(temporary)
            shutil.copytree(ex.starter, work, dirs_exist_ok=True)
            shutil.copytree(folder, work, dirs_exist_ok=True)
            result = check(ex, work)
            if ex.kind == "predict":
                failure, outputs = run_program(ex, ex.starter)
                if failure:
                    problems.append(f"the program to predict fails: {failure.message}")
                elif compare_output(ex.cases[0]["stdout"], outputs[0]):
                    problems.append("the expected prediction differs from the real output")
            return result

    if len(ex.hints) != 3:
        problems.append(f"has {len(ex.hints)} hints, not 3")
    for item in ex.snippets:
        actual = snippet_verdict(ex, item, ex.starter)
        if actual != item["verdict"]:
            problems.append(f"snippet {item['name']} is '{actual}', not '{item['verdict']}'")
    problems += unproved(ex.questions)
    started = outcome(ex.starter)
    if started.stage != ex.starter_fails:
        problems.append(f"starter gave '{started.stage}', expected '{ex.starter_fails}'")
    solved = outcome(ex.solution)
    if not solved.ok:
        problems.append(f"solution fails: {solved.message}")
    wrong = sorted(path for path in (ex.source / "wrong").glob("*") if path.is_dir())
    if not wrong:
        problems.append("has no wrong answers to test against")
    for folder in wrong:
        if outcome(folder).ok:
            problems.append(f"wrong answer '{folder.name}' was accepted")
    return problems


def verify(course, names=()):
    """Check exercises and mock exams alike; each knows how to verify itself."""
    course = [ex for ex in course if not names or any(name in ex.id for name in names)]
    workers = min(6, os.cpu_count() or 1)
    failed = 0
    with concurrent.futures.ThreadPoolExecutor(workers) as pool:
        for ex, problems in zip(course, pool.map(lambda ex: getattr(ex, "verify", lambda: verify_one(ex))(), course)):
            print((red("✗") if problems else green("✓")) + f" {ex.id}", flush=True)
            for problem in problems:
                print("    " + problem)
            failed += bool(problems)
    print(f"\n{len(course) - failed} of {len(course)} exercises are sound.")
    return 1 if failed else 0


# ---------------------------------------------------------------- commands


def main(arguments):
    for ending in (signal.SIGTERM, signal.SIGHUP):  # unwind, so the terminal is restored
        signal.signal(ending, lambda *_: sys.exit(1))
    parser = argparse.ArgumentParser(prog="./learn", description="Learn Java, and some assembly, by fixing small programs.")
    commands = parser.add_subparsers(dest="command")
    watch = commands.add_parser("watch", help="work through the exercises (the default)")
    watch.add_argument("name", nargs="?", help="open this exercise")
    asm = commands.add_parser("asm", help="work through the assembly exercises")
    asm.add_argument("name", nargs="?", help="open this exercise")
    paste = commands.add_parser("codedex", help="do the Codédex tasks here, to paste them there")
    paste.add_argument("name", nargs="?", choices=list(codedex.COURSES), help="which course")
    exam = commands.add_parser("mock", help="sit a timed mock exam")
    exam.add_argument("name", nargs="?", help="leave out to see them all")
    style = commands.add_parser("style", help="check your code against the course's style rules")
    style.add_argument("name", nargs="?")
    commands.add_parser("review", help="redo older exercises from memory")
    run = commands.add_parser("run", help="check one exercise once")
    run.add_argument("name", nargs="?")
    commands.add_parser("list", help="show all exercises and your progress")
    checking = commands.add_parser("verify", help="test the exercises themselves")
    checking.add_argument("names", nargs="*", help="only those whose name contains this")
    options = parser.parse_args(arguments)

    try:
        return dispatch(options)
    except LearnError as error:
        print(red(str(error)), file=sys.stderr)
        return 1
    except (KeyboardInterrupt, EOFError):
        print()
        return 0
    finally:
        Compiler.close()


def dispatch(options):
    course = load_course()
    mocks = mock.load_mocks()
    if options.command == "verify":
        require_java()
        return verify([*course, *mocks], options.names)

    if options.command == "list":
        print_list(course, Progress())
        return 0

    if options.command == "mock" and not options.name:
        mock.print_mocks(mocks, Progress())
        return 0

    if options.command == "codedex" and not options.name:
        progress = Progress()
        print(bold("\n Codédex courses") + "\n")
        for name, stage in codedex.COURSES.items():
            tasks = [ex for ex in course if ex.id.startswith(stage + "/")]
            print(f"  ./learn codedex {name:<10} {codedex.TRACKS[stage][9:]:<32} "
                  f"{sum(map(progress.is_done, tasks))}/{len(tasks)}")
        print("\n The Java tasks also come up in ./learn, each after its lesson.")
        return 0

    if options.command == "asm":
        if not shutil.which("gcc"):
            raise LearnError("gcc is not installed. Install it with:\n  sudo pacman -S gcc")
    elif options.command != "codedex" or options.name.startswith("java"):
        if not codedex.needs_no_java(course, getattr(options, "name", None)):
            require_java()
    with lock():
        if options.command == "mock":
            return mock.sit(mock.find_mock(mocks, options.name), Progress())
        return practise(options, course)


def practise(options, course):
    progress = Progress()
    today = dt.date.today()
    name = getattr(options, "name", None)
    if options.command == "asm":
        course = [ex for ex in course if ex.is_assembly]  # so that names mean assembly ones
    if options.command == "codedex":
        stage, name = codedex.COURSES[name], None
        path = [ex for ex in course if ex.id.startswith(stage + "/")]
    elif options.command == "asm" or name and find_exercise(course, name).is_assembly:
        path = [ex for ex in course if ex.is_assembly]  # the tracks stay apart
    elif name and find_exercise(course, name).is_codedex:
        path = [ex for ex in course if ex.track == find_exercise(course, name).track]
    else:
        path = codedex.merge(course)
    unfinished = [ex for ex in path if not progress.is_done(ex)]
    current = find_exercise(course, name) if name else (unfinished or path)[0]

    if options.command == "style":
        file = ROOT / "exercises" / current.id / current.edit
        if file.suffix != ".java" or not file.is_file():
            raise LearnError(f"There is no Java file of yours to check for {current.id}.")
        print(bold(current.id) + "\n" + describe_style(check_exercise_style(file)))
        return 0

    if options.command == "run":
        result = check(current, prepare(current, ROOT / "exercises"))
        print(bold(current.id) + "\n" + (green("✓ ") if result.ok else red("✗ ")) + result.message)
        if result.ok:
            progress.mark_done(current, today)
        return 0 if result.ok else 1

    due = progress.due(course, today)[:REVIEWS_PER_SESSION]
    if options.command == "review" and not due:
        print("Nothing to review today.")
        return 0
    if not sys.stdin.isatty():
        raise LearnError("This needs a terminal. To check once, use ./learn run")
    if options.command == "review":
        for ex in due:
            back_up(ex, ROOT / "review")
        Session(course, progress, ROOT / "review", due, reviewing=True).run(due[0])
        return 0

    if not unfinished and not name:
        print(green("You have finished every exercise on this track!"))
        print("Run ./learn review for revision, or ./learn watch NAME to reopen one.")
        return 0
    session = Session(path, progress, ROOT / "exercises", path)
    if due:
        print(f"\n {len(due)} exercise(s) to review. Press Enter to start new work, r to review first, q to quit.")
        with Keys() as keys:
            choice = keys.read()
        if choice == "q":
            return 0
        if choice == "r":
            return practise(argparse.Namespace(command="review"), course)
    session.run(current)
    return 0


import codedex  # noqa: E402  (last, because these use everything above)
import mock  # noqa: E402
