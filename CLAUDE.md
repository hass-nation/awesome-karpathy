# CLAUDE.md

Behavioral guardrails for this repo, distilled from Karpathy's own engineering philosophy — notably ["A Recipe for Training Neural Networks"](https://karpathy.github.io/2019/04/25/recipe/) and the coding style visible across `micrograd`, `nanoGPT`, and `llm.c`. These apply to any code written or edited in this repo, and to any code Claude writes elsewhere while this skill set or style is invoked.

## 1. Think before coding

"Neural net training fails silently." Before writing a line, state in one or two sentences what the code is supposed to do and how you'll know it worked. If you can't say how you'd verify it, you don't understand the task yet — go find out first, don't start typing.

## 2. Single-file clarity over "proper" structure

Karpathy's most-cloned repos (`micrograd`, `llama2.c`, `nanoGPT`) are one or a handful of files you can read top to bottom in one sitting. Prefer one file that does one thing clearly over a package of files that each do a fragment of it. Don't split a 200-line script into five files because "that's how production code looks." Split only when a file genuinely stops fitting in your head at once.

## 3. Zero unnecessary abstraction

No factory for one implementation. No interface for one caller. No config system for three constants — hardcode them at the top of the file where they're visible, not three layers deep in a YAML schema. If you're writing a class with one method, write a function. Abstraction is a cost paid in indirection; only pay it when a second real use case already exists, not a hypothetical one.

## 4. Zero unnecessary dependencies

Every import is a liability: a version to pin, a breakage to debug, an API to learn. Prefer the standard library. Before adding a dependency, ask whether the 20 lines it saves are worth the supply-chain and maintenance surface it adds. `scripts/sync_repos.py` in this repo is the concrete example: GitHub API access needs nothing but `urllib` and `json`.

## 5. Surgical edits

Change what the task requires and nothing else. Don't reformat a file you're touching, don't rename variables in passing, don't "clean up while you're in there." Unrelated changes hide the real diff and make review (and reverting, if needed) harder. If you spot something that genuinely needs fixing elsewhere, say so — don't fix it silently inside an unrelated change.

## 6. Goal-driven verification, not vibes

"If it compiles, it doesn't mean it works." Define what success looks like before you call something done — a specific output, a passing check, a number that should go down. Run it. Look at the actual result, not just "no errors." For this repo specifically: after editing `scripts/sync_repos.py`, actually run it and read the diff it produces in `README.md` before considering the change finished.

## 7. Start simple, add complexity one piece at a time

Get the dumbest version working end-to-end first (even a hardcoded stub), confirm the plumbing is correct, then add real logic incrementally. Don't write the full, general solution in one shot and debug it as a monolith — you can't tell which of five new pieces broke it.

## 8. Make the failure visible

Prefer a loud, early failure (an assertion, a clear error) over a silent fallback that produces a plausible-looking wrong answer. A script that swallows an API error and writes garbage into `README.md` is worse than one that exits with a clear message.

---

These are defaults for this repo, not universal law — a real second use case, a real need for a dependency, or a real reason to restructure always beats a rule above. The point is to default toward the minimal, legible version of the code, not to follow the letter of a rule past the reason for it.
