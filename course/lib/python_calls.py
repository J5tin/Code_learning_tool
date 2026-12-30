"""Runs a learner's file quietly, as a script, then tries some calls on what it defines."""
import contextlib
import io
import json
import re
import sys
import types

with open("calls_.json") as handle:
    calls = json.load(handle)
file, mark = sys.argv[1:]
module = types.ModuleType("__main__")
module.__file__ = file
sys.modules["__main__"] = module
sys.argv = [file]
names = module.__dict__
out = sys.stdout
printed = io.StringIO()
with open(file, encoding="utf-8") as handle, contextlib.redirect_stdout(printed):
    try:
        exec(compile(handle.read(), file, "exec"), names)
    except SystemExit:
        pass


def shown(*things):
    """Print whether the learner's program printed all of these, in this order. Spaces do not matter."""
    text, at = " ".join(printed.getvalue().split()), 0
    for thing in things:
        wanted = re.escape(" ".join(str(thing).split()))
        found = re.compile(rf"(?<![\w.]){wanted}(?!\w|\.\d)").search(text, at)
        if not found:
            return print(False)
        at = found.end()
    print(True)


def numbers(wanted, by=0.01, last=False):
    """The same for numbers that may be rounded. last: they must be the last ones it printed."""
    given = [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?(?:e[-+]?\d+)?", printed.getvalue())]
    if last:
        given = given[-len(wanted):]
    rest = iter(given)
    print(all(any(abs(n - want) <= by for n in rest) for want in wanted))


names["shown_"], names["numbers_"] = shown, numbers
for call in calls:
    kept = io.StringIO()
    try:
        with contextlib.redirect_stdout(kept):
            if "gives" in call:
                answer = repr(eval(call["code"], names))
            else:
                exec(call["code"], names)
                answer = kept.getvalue()
    except (Exception, SystemExit) as error:
        answer = f"an error: {type(error).__name__}: {error}"
    out.write(answer + mark)
plots = sys.modules.get("matplotlib.pyplot")
if plots and plots.get_fignums():
    plots.savefig("plot.png", bbox_inches="tight")
