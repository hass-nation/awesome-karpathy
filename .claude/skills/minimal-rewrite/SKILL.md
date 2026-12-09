---
name: minimal-rewrite
description: Refactors over-engineered code into clean, minimal, hackable code in Karpathy's style — strips unnecessary abstraction layers, config systems, and dependencies. Use when the user asks to simplify, de-bloat, or rewrite a module to be more minimal/readable.
---

# minimal-rewrite

Converts bloated, heavily-abstracted modules into the single-file, zero-unnecessary-dependency style used throughout Karpathy's repos (`micrograd`, `nanoGPT`, `llama2.c`, `llm.c`). The target is code a competent engineer can read top to bottom in one sitting and immediately understand and modify — not code that is merely shorter.

See `CLAUDE.md` in this repo for the full philosophy this skill enforces.

## When to use this

The user asks to simplify, flatten, de-bloat, strip abstractions from, or rewrite a file/module to be more minimal, hackable, or "Karpathy-style." This is a refactor, not a rewrite of behavior — the goal is identical observable behavior with drastically less structure.

## Process

1. **Read the whole module first**, including its call sites, before changing anything. You cannot safely remove an abstraction without knowing whether anything else in the codebase actually needs it.

2. **Find the bloat.** Look specifically for:
   - **Single-implementation interfaces/abstract base classes** — a `Strategy` pattern, factory, or plugin system with exactly one concrete implementation in the codebase.
   - **Config objects for constants that never change at runtime** — a `Config` dataclass or YAML/JSON schema for values that are, in practice, hardcoded everywhere they're used.
   - **Indirection with no second caller** — a helper function, wrapper class, or "manager" object that exists between a caller and a single underlying operation, with only one caller.
   - **Dependencies doing something the standard library already does** — a library pulled in for one function that `itertools`, `json`, `urllib`, or a dozen lines of plain code would cover.
   - **Defensive code for impossible states** — error handling, type-checking, or fallbacks for inputs that cannot actually occur given how the function is called internally.
   - **Needless file/module fragmentation** — a package of 6 small files that each exist only to hold one class used once, where reading the logic means jumping between files instead of scrolling.

3. **Confirm scope before deleting broadly.** If removing an abstraction would change a public API, affect other modules, or delete something that looks intentionally extensible for a near-term known need (not a hypothetical one), flag it and ask, rather than deleting silently.

4. **Rewrite, don't just delete.** Inline single-use abstractions at their one call site. Collapse config objects into top-of-file constants. Merge files that exist only to split up one coherent piece of logic. Replace a dependency with the stdlib equivalent when it's a straightforward swap. Keep names and structure obvious — minimal doesn't mean cryptic; `nanoGPT`'s `model.py` is short because it's direct, not because it's golfed.

5. **Preserve behavior exactly.** This is a structural refactor. Run existing tests (or exercise the code manually) before and after to confirm nothing changed functionally. If there is no test coverage, say so and verify manually before claiming done — per `CLAUDE.md` rule 6, "goal-driven verification, not vibes."

6. **Show a before/after diff summary**: what was removed (abstraction/dependency/file) and why it was safe to remove (e.g. "only one caller, confirmed via grep"). This is what lets the user trust the rewrite instead of re-reviewing every line.

## What this skill does NOT do

- Does not change behavior, fix bugs, or add features — flag those separately instead of bundling them into the simplification.
- Does not remove abstractions that have a second real caller today, even if the skill's author thinks the abstraction is ugly.
- Does not strip error handling at genuine system boundaries (user input, network calls, file I/O) — only internal defensive code for states that can't occur.
- Does not blindly minimize line count — a 10-line unreadable one-liner is not the goal; a 15-line obvious block beats a 5-line clever one.
