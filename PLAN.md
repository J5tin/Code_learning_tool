# Learning tool: plan

A local, rustlings-style tool: open a broken or incomplete file in Neovim, save,
and get checked immediately. Java first (language basics, then CS2030S), with
x86-64 assembly as a hobby track.

**Success test:** solve an unfamiliar CS2030S-style problem unaided, a week after
last touching the topic.

**Deadline:** finish the Java basics (the Codédex Java topics) by 11 January 2027.

## Schedule to 11 January

| Date | Work |
|---|---|
| 29 Dec | First slice ready and tried; stage 1, Hello World (5) |
| 30 Dec | Stage 2, Variables (5) |
| 31 Dec | Stage 3, Control Flow (5) |
| 1 Jan | Stage 4, Loops (5) |
| 2 Jan | Review: blank-file tasks on stages 1-4 |
| 3 Jan | Stage 5, Arrays (5) |
| 4-5 Jan | Stage 6, Methods (6) |
| 6 Jan | Review: blank-file tasks on stages 5-6 |
| 7-8 Jan | Stage 7, Classes and Objects (6) |
| 9 Jan | Stage 8, Utility Classes (5) |
| 10 Jan | Catch-up |
| 11 Jan | Small project from a blank file |

Each exercise links to the matching Codédex one. Until 11 January, leave
CS2030S, assembly and Checkstyle/PMD alone unless you are ahead.

## Decisions

| Topic | Choice | Reason |
|---|---|---|
| Runner | Python, standard library only | It only drives `javac`/`java`/`gcc`; no build step |
| Java | JDK 25 (`jdk25-openjdk`) | CS2030S uses Java 25 only |
| Java tests | Small in-house assertion helper, visible to the learner | No dependencies; reading tests is a skill |
| Style | Checkstyle + PMD, after 11 January | CS2030S submissions run both |
| Assembly | x86-64 Linux, GAS with Intel syntax | `as`, `gcc`, `gdb` already installed |
| Content | Original exercises, linking to the source page | No open licence found for either source |

## Build order

### 0. Setup
- [x] Install JDK 25
- [x] `git init`, ignoring `CS2030S.zip`

### 1. First slice (Java only)
- [x] Five Hello World exercises, including a prediction and a blank file
- [x] Checks for calling methods directly and for "this client must not compile"
- [x] `run` and `verify`
- [x] `watch` with hints, list, reset and saved progress; spaced `review`
- [ ] Learner does all five in Neovim; fix friction before adding more

### 2. Java basics (42 exercises, written)
Same topics as Codédex, with new scenarios.

| Stage | Codédex chapter | Its exercises |
|---|---|---|
| 1 | Hello World | 5 |
| 2 | Variables | 5 |
| 3 | Control Flow | 5 |
| 4 | Loops | 5 |
| 5 | Arrays | 5 |
| 6 | Methods | 6 |
| 7 | Classes and Objects | 6 |
| 8 | Utility Classes | 5 |

### 3. CS2030S (74 exercises, written)
Every unit from 1 to 40 has at least one exercise, and every stage ends with a review task.

| Stage | Units | Focus | Capstone |
|---|---|---|---|
| A | 1-10 | Compilation, types, encapsulation, static, heap/stack | Car park |
| B | 11-19 | Inheritance, dispatch, LSP, interfaces, class diagrams | Event simulator |
| C | 20-23 | Wrappers, casting, variance, exceptions | Parcel depot |
| D | 24-28 | Generics, erasure, wildcards, inference | Generic `Stack<T>` |
| E | 29-32 | Immutability, nested classes, lambdas, `Box`/`Maybe` | Own `Maybe<T>` |
| F | 33-37 | Lazy, infinite list, streams, Loggable, monads | Own `InfiniteList<T>` |
| G | 38-40 | Parallel streams, threads, `CompletableFuture` | Price finder |

Unit 0 is reading only.

### 3c. Codédex tasks to copy over (618 in 24 courses, written)

| Track | Courses |
|---|---|
| Computer Science | Java 42 (also mixed into `./learn`), Python 43, Data Structures & Algorithms 19, Command Line 12, SQL 27, C++ 46 |
| More languages | Intermediate Java 21, Intermediate Python 20, C# 52, Lua 21 |
| Web | HTML 26, CSS 31, JavaScript 44, Intermediate JavaScript 12, React 41, Node.js 24, Git & GitHub 12 |
| Data and AI | NumPy 11, pandas 13, Matplotlib 15, Machine Learning 29, Generative AI 24 |
| Games | p5.js 6, Phaser 27 |

Checked by `codedex.py` and the helpers in `course/lib`. The real task was public for 103 of them,
only a sample solution for 442, and nothing for 73; the screen says which.

- [x] Codex solved the first 230 without seeing the solutions, and its findings are fixed
- [x] Codex solved the other 388 too: 386 at the first try. It also handed in 113 wrong answers and
  44 unusual but right ones. The weak checks that this showed are fixed
- [ ] Paste a few into Codédex and see if it accepts them; adjust the tasks if not
- [ ] Play the games' sample solutions in a real browser (they are checked with imitations)
- Not made: GitHub Copilot and UI/UX design (nothing a program can check here), and the final
  projects of Python, JavaScript, HTML and CSS (free projects)

Added after going through the zip, for what the papers test and the units did not:
- An exam drill per stage (56 questions): stack and heap counting, the two steps of
  dispatch, exception flow, inference, capture, stream results, monad laws, possible
  async outputs. Most answers are proved by running Java during `verify`.
- Three exam-style exercises: `instanceof` to polymorphism, one-statement streams,
  a call graph turned into futures.

### 3b. Mock exams (7, written)

| Name | Paper | Time | Marks | When to sit it |
|---|---|---|---|---|
| `quiz` | Units 1-22 | 45 min | 20 | After stage C |
| `pe1a`, `pe1b` | Practical 1: inheritance, exceptions | 90 min | 20 | After stage C |
| `midterm` | Units 1-28 | 75 min | 40 | After stage D |
| `pe2a`, `pe2b` | Practical 2: generics, functional style | 120 min | 25, 40 | After stage F |
| `final` | Everything | 120 min | 60 | After stage G |

Practicals lose marks for style, compiler warnings and asking for types, as in the
real papers. Then sit the real past papers in the zip: they are the best practice left.

Still open:
- [ ] PMD (its rules are not in the zip)
- [ ] Free-text questions, such as explaining an LSP violation, cannot be marked by a
      program; practise those with the papers' comments

### 4. Assembly (28 exercises, written)
Registers and exit codes, `write` syscall, arithmetic and flags, branches and
loops, memory and addressing, stack and calling convention, strings and arrays,
functions called from C, reading compiler output, `gdb` throughout.

## Using CS2030S.zip (a friend's AY26/27 S1 material)

| In the zip | Use |
|---|---|
| Lecture slides, notes, problem sets and comments | Set scope and depth for each unit |
| Exercises 1-7 (task sheets, some tests) | Model for the capstones: bank simulation, `Box`, `Maybe`, lazy lists |
| PE1/PE2 practice and past papers | Target difficulty; timed mocks at the end |
| Midterms, finals, quizzes | Ideas for "predict the output" exercises |
| `CS2030STest.java`, Checkstyle config | Match the course's test style and style rules |

- Exercises stay original. The friend's code is not copied into lessons or solutions.
- The zip stays out of git and is never published.
- Many diagnostic quizzes are images and need reading by eye.

## Exercise format

Lesson, starter file, visible tests, three hints of increasing detail, solution.

- Kinds: fix it, make tests pass, predict the output or type, must not compile,
  refactor, write from a blank file, write the tests, capstone.
- Scaffolding shrinks within each stage; every stage ends with a blank-file task.
- Predictions are locked in before the answer is shown.
- Solutions unlock on a pass, or after an attempt; the latter is marked
  "assisted" and comes back for a retry.
- Finished topics return later as short review exercises.

## `verify`: checking the exercises themselves

Every exercise must satisfy all of these before it is used:
- The starter fails and the solution passes.
- At least one plausible wrong answer is rejected.
- "Must not compile" checks first compile a valid client, then require the
  invalid one to fail with the expected error.
- Each check compiles in a fresh directory and has a timeout.
- Exercises are checked in parallel, with a capped number of workers.

## Hard to check automatically

| Units | Approach |
|---|---|
| 4-6, 9, 16, 19 (design) | Behaviour tests plus a self-review checklist |
| 10-15, 21 (dispatch, memory) | Predict first, then run |
| 22-28 (types) | Valid and invalid client code; expected warnings |
| 29-31 (purity) | Probes for mutation and aliasing |
| 33-35 (laziness) | Count evaluations; suppliers that throw if forced |
| 36-37 (monad laws) | Test the laws on samples; this is not a proof |
| 38-40 (concurrency) | Latches and barriers, never sleep-based timing |

## Sources
- CS2030S AY26/27 S1: https://nus-cs2030s.github.io/2627-s1/index.html
- Codédex Java: https://www.codedex.io/java
- Codédex solutions repo: https://github.com/codedex-io/java-101
