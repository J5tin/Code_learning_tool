# Learn Java, and some assembly

A rustlings-style trainer: fix a small program, save, see at once if it works.

    sudo pacman -S jdk25-openjdk    # once
    ./learn                         # start, or carry on

Keep `./learn` in one window and Neovim in another. The screen names the file to edit.

| Command | What it does |
|---|---|
| `./learn` | Continue at your next unfinished exercise |
| `./learn watch NAME` | Open a particular exercise, e.g. `comments` |
| `./learn review` | Redo exercises that are due for review |
| `./learn run NAME` | Check one exercise once |
| `./learn style [NAME]` | Check your code against the CS2030S style rules (or press `c`) |
| `./learn mock [NAME]` | Sit a timed mock exam; without a name, list them |
| `./learn codedex [COURSE]` | The Codédex tasks; without a name, list the 24 courses |
| `./learn asm [NAME]` | The assembly track |
| `./learn list` | Show your progress |
| `./learn verify [NAME]` | Test the exercises themselves |

Stages 01-08 are Java basics. Stages 09-15 follow CS2030S units 1-40; near the end of
each, `x_` exercises and the `y_exam_drill` quiz are at exam level. Assembly has its own track
and never appears in `./learn`.

In a mock exam the clock keeps running if you leave. Your marks are kept in `./learn mock`.
The style check uses the course's own rules, taken from `CS2030S.zip` in this folder.

## Codédex
Do the task here, then hand it in there. When it passes, press `y` to copy your code and `o`
to open the page. The Java tasks also come up in `./learn`, each after its lesson.

Most of Codédex's task texts need a login, so the tasks here are written from its public
lessons and sample solutions. The screen says when to compare with the real page: your code may
need changes there. React tasks use one file here, but several on Codédex.

Some courses need more than Java. The checker tells you when something is missing.

| Courses | Install once |
|---|---|
| python, python2, dsa, genai | nothing |
| cpp | `sudo pacman -S gcc` |
| sql | nothing |
| shell, git | `sudo pacman -S bubblewrap git` (your commands run shut off from your own files) |
| js, js2, html, css, node, p5js, phaser | `sudo pacman -S nodejs npm` |
| lua | `sudo pacman -S lua` |
| csharp | `sudo pacman -S dotnet-sdk` |
| numpy, pandas, matplotlib, ml | `python3 -m venv .venv` and `.venv/bin/pip install -r course/lib/data.txt` |
| react | `npm install --prefix course/lib/react --ignore-scripts` |

Next to your code, Matplotlib tasks leave `plot.png` and React tasks `preview.html`: open them to see
your work. Games are checked with a small imitation of p5.js and Phaser, without a screen; open
`index.html` in a browser to play them.

Your files are in `exercises/`. Reset moves your version to `.learn/backups/`.

Solutions sit in `course/`, so avoid browsing there.

Runner tests: `python3 -m unittest discover tests`. The roadmap is in `PLAN.md`.
