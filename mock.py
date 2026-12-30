"""Timed mock exams, kept in course/mocks/NAME.

A written paper is one text file with an "Answer N:" line per question.
A practical has several parts, each marked by its own test class.
The clock keeps running if you leave, just like the real thing.
"""

import datetime as dt
import math
import re
import shutil
import tempfile
import time
import tomllib
from dataclasses import dataclass
from pathlib import Path

import runner
from runner import LearnError, bold, dim, green, indent, red, yellow

PAPER = "paper.txt"
STYLE_LIMIT = 4  # the most marks that style can cost, as in past papers


@dataclass(frozen=True)
class Mock:
    name: str
    source: Path
    title: str
    minutes: int
    questions: tuple  # a written paper: like a quiz's questions, with "marks"
    parts: tuple  # a practical: "name", "marks", "test", "files" and maybe "needs", "rejects"
    bans: tuple = ()  # "shape", "message", "marks": habits that cost marks anywhere

    @property
    def id(self):
        return f"mocks/{self.name}"

    @property
    def starter(self):
        return self.source / "starter"

    @property
    def tests(self):
        return self.source / "tests"

    @property
    def out_of(self):
        return sum(item["marks"] for item in self.questions or self.parts)

    def verify(self):
        return verify_mock(self)


def load_mocks(root=runner.ROOT):
    mocks = []
    for path in sorted((root / "course" / "mocks").glob("*/mock.toml")):
        data = tomllib.loads(path.read_text())
        mocks.append(Mock(path.parent.name, path.parent, data["title"], data["minutes"],
                          tuple(data.get("questions", [])), tuple(data.get("parts", [])),
                          tuple(data.get("bans", []))))
    return mocks


def find_mock(mocks, name):
    matches = [item for item in mocks if item.name == name] or \
        [item for item in mocks if name in item.name]
    if len(matches) != 1:
        raise LearnError("Choose one of: " + ", ".join(item.name for item in matches or mocks))
    return matches[0]


def history(progress, item):
    return progress.data.setdefault("mocks", {}).setdefault(item.name, {"results": []})


def print_mocks(mocks, progress):
    print("\n" + bold(" Mock exams") + "\n")
    for item in mocks:
        record = history(progress, item)
        best = max((result["marks"] for result in record["results"]), default=None)
        note = yellow("in progress") if "started" in record else \
            f"best {best:g}/{item.out_of}" if best is not None else dim("not tried")
        print(f"  {item.name:<10} {item.title:<44} {item.minutes:>3} min  "
              f"{item.out_of:>3} marks  {note}")
    print("\n Start one with ./learn mock NAME")


# ---------------------------------------------------------------- marking


@dataclass(frozen=True)
class Mark:
    name: str
    got: float
    marks: float
    note: str


def mark_written(item, folder):
    try:
        answers = runner.read_answers(folder / PAPER)
    except FileNotFoundError:
        answers = {}
    marked = []
    for question in item.questions:
        answer = answers.get(question["name"], "")
        right = bool(answer) and runner.is_right(question, answer)
        marked.append(Mark(question["name"], question["marks"] if right else 0, question["marks"],
                           "" if right else runner.explained("Answer", question["answer"], question["why"])))
    return marked


def mark_part(item, part, folder):
    """Marks in proportion to the checks passed, rounded down to a half."""
    exercise = runner.Exercise(
        id=item.id, source=item.source, title=part["name"], kind="test", main=part["test"],
        edit=part["files"][0], lesson="", task="", hints=(), links=(), cases=(),
        needs=tuple(part.get("needs", [])), starter_fails="", rejects=tuple(part.get("rejects", [])))
    result = runner.check(exercise, folder)
    if result.ok:
        return Mark(part["name"], part["marks"], part["marks"], "")
    share = 0
    counts = re.match(r"(\d+) of (\d+) checks failed", result.message)
    if result.stage == "tests" and counts:
        share = 1 - int(counts[1]) / int(counts[2])
    elif result.stage == "reject":
        share = 0.5
    if share and runner.check_source(exercise, folder).ok is False:
        share = 0
    return Mark(part["name"], math.floor(part["marks"] * share * 2) / 2, part["marks"],
                result.message)


def own_files(item, folder):
    """The learner's Java files: not the tests, nor given files left as they were."""
    def given(path):
        original = item.starter / path.name
        return (item.tests / path.name).exists() or \
            original.exists() and original.read_bytes() == path.read_bytes()
    return [path for path in sorted(folder.glob("*.java")) if not given(path)]


def penalties(item, folder):
    """Marks lost for compiler warnings and for style, with the reasons."""
    lost = []
    files = own_files(item, folder)
    with tempfile.TemporaryDirectory(prefix="learn-") as classes:
        warnings = [failure.message for path in files if (failure := runner.compile_java(
            path, folder, classes, lint="unchecked,rawtypes")) and "warning: " in failure.message]
    if warnings:
        lost.append((1, "The compiler gives warnings:\n"
                     + "\n".join(line for text in warnings for line in text.split("\n")
                                 if "warning: [" in line)))
    for ban in item.bans:
        guilty = [path.name for path in files if runner.check_shape(ban["shape"], path)]
        if guilty:
            lost.append((ban["marks"], f"{ban['message']} ({', '.join(guilty)})"))
    try:
        found = runner.check_style(files)
    except LearnError as error:
        return [*lost, (0, f"Style was not marked: {error}")]
    if found:
        rules = len({rule for _, _, rule in found})
        lost.append((min(STYLE_LIMIT, rules / 2), runner.describe_style(found)))
    return lost


def mark(item, folder):
    """Returns (list of Mark, list of penalties, total)."""
    if item.questions:
        marked, lost = mark_written(item, folder), []
    else:
        marked = [mark_part(item, part, folder) for part in item.parts]
        lost = penalties(item, folder)
    total = sum(part.got for part in marked) - sum(marks for marks, _ in lost)
    return marked, lost, max(0, total)


# ---------------------------------------------------------------- sitting one


CHECKLIST = """Now read your own code. Tests cannot see these, but a marker can:
- Does each class do its own work, or do others ask it for data and decide?
- Could any field or method be private?
- Is every override marked @Override?
- Did you copy code that a parent class or one shared method could hold?
- Are strings and objects compared with equals, not ==?
- Do parameters use ? extends for what you read, and ? super for what you fill?"""


def sit(item, progress):
    if not runner.sys.stdin.isatty():
        raise LearnError("A mock exam needs a terminal.")
    base = runner.ROOT / "exercises"
    record = history(progress, item)
    with runner.Keys() as keys:
        if "started" not in record:
            kind = "Written paper" if item.questions else "Practical"
            print(f"\n {bold(item.title)}\n\n {kind}: {item.minutes} minutes, {item.out_of} marks.\n"
                  " No notes, no internet, and the clock does not stop if you leave.\n\n"
                  " Press Enter to start, or q to go back.", flush=True)
            while (key := keys.read()) != "\n":
                if key == "q":
                    return 0
            runner.back_up(item, base)
            record["started"] = time.time()
            progress.save()
        folder = runner.prepare(item, base)
        deadline = record["started"] + 60 * item.minutes
        saved = runner.ROOT / ".learn" / "mocks" / item.name
        if time.time() < deadline and record.get("saved") != record["started"]:
            shutil.rmtree(saved, ignore_errors=True)  # left over from an earlier attempt
            record["saved"] = record["started"]
            progress.save()
        note = ""
        while time.time() < deadline:
            draw(item, folder, note)
            note = ""
            key = wait(keys, deadline, lambda: keep(folder, saved, deadline))
            if key == "q":
                print("\n The clock is still running. Come back with "
                      f"./learn mock {item.name}")
                return 0
            if key == "t":
                print("\n Checking...", flush=True)
                note = progress_so_far(item, folder)
            elif key == "f":
                keys.forget()
                print("\n Hand it in now? [y/N]", flush=True)
                if keys.read(max(0, deadline - time.time())) == "y":
                    break
        keep(folder, saved, deadline)
        folder = saved
    finish(item, folder, record, progress, deadline)
    return 0


def draw(item, folder, note):
    if runner.COLOUR:
        print("\033[2J\033[3J\033[H", end="")
    print(bold(f" {item.title}") + f"   {item.out_of} marks\n")
    print(" Paper: " + bold(str((folder / PAPER).relative_to(runner.ROOT))))
    if item.questions:
        print(' Write each answer after its "Answer N:" line, in the same file.')
    else:
        print(" Write your code in the same folder. Run the tests as often as you like.")
    if note:
        print("\n" + indent(note))
    test = "[t] how many answered" if item.questions else "[t] run the tests"
    print(f"\n {test}   [f] finish   [q] leave", flush=True)


def keep(folder, saved, deadline):
    """Copy what was saved in time. Work saved after the deadline never replaces it."""
    saved.mkdir(parents=True, exist_ok=True)
    for path in [*folder.glob("*.java"), *folder.glob("*.txt")]:
        try:
            if path.stat().st_mtime <= deadline:
                shutil.copy2(path, saved / path.name)
        except FileNotFoundError:
            pass  # the editor is just replacing it
    if time.time() < deadline:
        for path in saved.iterdir():
            if not (folder / path.name).exists():
                path.unlink()


def wait(keys, deadline, each_second):
    """Show the clock until a key is pressed or time runs out."""
    while (left := deadline - time.time()) > 0:
        each_second()
        clock = f"{int(left) // 60}:{int(left) % 60:02d} left"
        print("\r " + (red(clock) if left < 600 else clock) + "   ", end="", flush=True)
        key = keys.read(min(1, left))
        if key:
            return key
    return None


def progress_so_far(item, folder):
    if item.questions:
        try:
            answers = runner.read_answers(folder / PAPER)
        except FileNotFoundError:
            return f"Cannot find {PAPER}."
        done = sum(bool(answers.get(question["name"])) for question in item.questions)
        return f"{done} of {len(item.questions)} answered."
    lines = []
    for part in item.parts:
        got = mark_part(item, part, folder)
        lines.append(green(f"✓ {got.name}: all tests pass") if not got.note else
                     red(f"✗ {got.name}: ") + got.note)
    return "\n\n".join(lines)


def finish(item, folder, record, progress, deadline):
    print("\n Marking...\n", flush=True)
    marked, lost, total = mark(item, folder)
    minutes = math.ceil((min(time.time(), deadline) - record["started"]) / 60)
    record["results"].append({"date": dt.date.today().isoformat(), "marks": total,
                              "minutes": minutes})
    del record["started"]
    progress.save()
    print(report(item, marked, lost, total, minutes))


def report(item, marked, lost, total, minutes):
    lines = [bold(f" {item.title}: {total:g} out of {item.out_of}") + f", in {minutes} minutes", ""]
    for part in marked:
        colour = green if part.got == part.marks else red
        lines.append(colour(f" {part.name}: {part.got:g}/{part.marks:g}"))
        if part.note:
            lines.append(indent(part.note, "   "))
    for marks, reason in lost:
        lines += ["", yellow(f" Marks lost: {marks:g}"), indent(reason, "   ")]
    if item.parts:
        solution = (item.source / "solution").relative_to(runner.ROOT)
        lines += ["", indent(CHECKLIST), "", f" One possible solution: {solution}"]
    return "\n".join(lines)


# ---------------------------------------------------------------- verify


def verify_mock(item):
    """Return the problems with one mock exam's own materials."""
    paper = (item.starter / PAPER).read_text()
    if item.questions:
        problems = runner.unproved(item.questions)
        problems += [f"the paper has no 'Answer {question['name']}:' line"
                     for question in item.questions
                     if f"\nAnswer {question['name']}:" not in paper]
        return problems

    def total(*overlays):
        with tempfile.TemporaryDirectory(prefix="learn-verify-") as temporary:
            for folder in (item.starter, *overlays):
                shutil.copytree(folder, temporary, dirs_exist_ok=True)
            return mark(item, Path(temporary))

    problems = []
    solution = item.source / "solution"
    marked, lost, best = total(solution)
    if best != item.out_of:
        problems.append("the solution does not get full marks:\n" + report(item, marked, lost, best, 0))
    untouched = total()[2]
    if untouched > item.out_of * 0.2:
        problems.append(f"the untouched starter already gets {untouched:g}")
    wrong = [path for path in sorted((item.source / "wrong").glob("*")) if path.is_dir()]
    if not wrong:
        problems.append("has no wrong answers to test against")
    for folder in wrong:
        if total(solution, folder)[2] == item.out_of:
            problems.append(f"wrong answer '{folder.name}' got full marks")
    return problems
