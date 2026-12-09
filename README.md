# awesome-karpathy

> Everything Andrej Karpathy built, organized from autograd to bare-metal CUDA — plus drop-in Claude Code skills to study and code in his style.

Andrej Karpathy's public work is one of the best "zero to hero" curricula in deep learning: it starts at a 150-line autograd engine and ends at training GPT-style models in raw CUDA. This repo indexes all of it — repos, essays, talks — into a single progressive learning path, keeps the star counts and links live via a weekly GitHub Action, and ships two [Claude Code](https://claude.com/claude-code) skills so you can study his code Socratically or refactor your own code down to his level of minimalism.

**What's here:**
- A 4-tier curriculum, foundations → GPT-from-scratch → bare-metal C/CUDA → agents & tools
- A live, auto-updating table of every repo's star count (see markers below)
- `curriculum/*.md` study guides with reading order and hands-on exercises per repo
- `.claude/skills/` — a Socratic tutor and a minimal-rewrite refactorer, ready to drop into any project
- `CLAUDE.md` — Karpathy's engineering philosophy distilled into guardrails Claude Code actually follows

---

## Curriculum

Repos are grouped into four tiers. Work top to bottom within a tier; tiers build on each other. Star counts below are live — refreshed weekly by [`scripts/sync_repos.py`](scripts/sync_repos.py) via [`.github/workflows/sync.yml`](.github/workflows/sync.yml), last fetched directly from the GitHub API.

<!-- REPO-TABLE:START -->

**Tier 1: Foundations**

| Repo | Stars | Complexity | Core Concept | Prerequisite |
|------|------:|------------|--------------|---------------|
| [micrograd](https://github.com/karpathy/micrograd) | 19.3k | ~150 lines | Reverse-mode autograd from scratch | Python basics |
| [nn-zero-to-hero](https://github.com/karpathy/nn-zero-to-hero) | 26.2k | 8 lectures | Backprop to GPT, taught step by step | micrograd |
| [makemore](https://github.com/karpathy/makemore) | 4.6k | ~250 lines | Autoregressive char-level language models | nn-zero-to-hero |
| [minbpe](https://github.com/karpathy/minbpe) | 11.1k | ~400 lines | Byte Pair Encoding tokenization | makemore |

**Tier 2: GPT From Scratch**

| Repo | Stars | Complexity | Core Concept | Prerequisite |
|------|------:|------------|--------------|---------------|
| [minGPT](https://github.com/karpathy/minGPT) | 25.1k | ~300 lines | Minimal, readable GPT implementation | minbpe |
| [nanoGPT](https://github.com/karpathy/nanoGPT) | 65.5k | ~600 lines | Fast, trainable GPT-2-style training loop (deprecated in favor of nanochat, but still the clearest read) | minGPT |
| [nanochat](https://github.com/karpathy/nanochat) | 61.2k | Full-stack | End-to-end ChatGPT clone, $100 budget | nanoGPT |

**Tier 3: Bare-Metal C & CUDA**

| Repo | Stars | Complexity | Core Concept | Prerequisite |
|------|------:|------------|--------------|---------------|
| [llama2.c](https://github.com/karpathy/llama2.c) | 20.5k | ~1 file C | LLM inference with zero dependencies | nanoGPT |
| [llm.c](https://github.com/karpathy/llm.c) | 31.7k | ~1 file CUDA | LLM training in raw C/CUDA, no PyTorch | llama2.c |

**Tier 4: Autonomous Agents, Utilities & Classic ML**

| Repo | Stars | Complexity | Core Concept | Prerequisite |
|------|------:|------------|--------------|---------------|
| [autoresearch](https://github.com/karpathy/autoresearch) | 101.7k | Agentic | Autonomous research agents on nanochat | nanochat |
| [llm-council](https://github.com/karpathy/llm-council) | 27.4k | Small app | Multiple LLMs deliberating on one answer | nanochat |
| [rendergit](https://github.com/karpathy/rendergit) | 2.5k | ~1 file | Flatten a git repo into one static page | none |
| [reader3](https://github.com/karpathy/reader3) | 3.9k | Small app | Reading books together with LLMs | none |
| [arxiv-sanity-lite](https://github.com/karpathy/arxiv-sanity-lite) | 1.7k | Small app | TF-IDF/SVM paper recommender | none |
| [convnetjs](https://github.com/karpathy/convnetjs) | 11.2k | JS library | CNNs trained entirely in the browser | none |
| [char-rnn](https://github.com/karpathy/char-rnn) | 12.2k | Torch/Lua | Character-level RNNs (LSTM/GRU) | makemore |

<!-- REPO-TABLE:END -->

> Note: `microgpt` does not currently exist as a public `karpathy/*` repository and has been omitted from the table above pending verification. If it is published, the next sync run will pick it up automatically — just add it to `scripts/sync_repos.py`'s `TIERS` list.

Study guides with reading order, key files, and exercises for each tier live in [`curriculum/`](curriculum/):

1. [curriculum/01-foundations.md](curriculum/01-foundations.md)
2. [curriculum/02-gpt-from-scratch.md](curriculum/02-gpt-from-scratch.md)
3. [curriculum/03-c-and-cuda.md](curriculum/03-c-and-cuda.md)
4. [curriculum/04-agents-and-tools.md](curriculum/04-agents-and-tools.md)

---

## Essays

Karpathy's writing is as foundational as his code. Read in this order:

| Essay | Why it matters |
|---|---|
| [Software 2.0](https://karpathy.medium.com/software-2-0-a64152b37c35) | The thesis underlying all of his later work: neural nets are a new way to write programs, where the "code" is weights found by optimization instead of written by hand. |
| [The Unreasonable Effectiveness of Recurrent Neural Networks](https://karpathy.github.io/2015/05/21/rnn-effectiveness/) | A hands-on intuition-builder for sequence models, written before Transformers existed — pairs directly with `char-rnn`. |
| [A Recipe for Training Neural Networks](https://karpathy.github.io/2019/04/25/recipe/) | The practical, battle-tested checklist for actually getting a model to train: start simple, overfit a single batch, add complexity one piece at a time. This is the philosophy `CLAUDE.md` in this repo is built on. |
| [microgpt](https://github.com/karpathy/microgpt) *(unverified — see note above)* | Listed in some secondary sources as a minimal GPT write-up; not currently a resolvable `karpathy/*` repo or post. Treat as unconfirmed until a canonical link surfaces. |

## Talks

| Talk | Why it matters |
|---|---|
| [State of GPT](https://www.youtube.com/watch?v=bZQun8Y4L2A) (Microsoft Build 2023) | The clearest existing explanation of the full GPT training pipeline: pretraining, SFT, RLHF, and how to actually use these models. |
| [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI) | A from-scratch, no-slides walkthrough of how models like ChatGPT are built and how to think about their capabilities and failure modes. |
| [Let's build GPT: from scratch, in code, spelled out](https://www.youtube.com/watch?v=kCc8FmEb1nY) | The lecture version of `nanoGPT` / `nn-zero-to-hero` — watch alongside Tier 2. |

---

## Claude Code skills

This repo ships two skills under `.claude/skills/`. Drop the `.claude/` folder into any project (or just use this repo as your working directory) and Claude Code will pick them up automatically.

### `karpathy-tutor`
A Socratic tutor for reading `micrograd`, `nanoGPT`, and `llm.c` line-by-line. It asks what a line or function does *before* explaining it, so you build real understanding instead of passively scrolling code.

```
Use the karpathy-tutor skill to walk me through micrograd/engine.py
```

### `minimal-rewrite`
A refactoring skill that strips enterprise bloat — unnecessary abstraction layers, config systems, dependencies — out of a module and rewrites it in Karpathy's single-file, hackable style.

```
Use the minimal-rewrite skill on src/models/trainer.py
```

### Quick start

```bash
git clone https://github.com/<your-org>/awesome-karpathy.git
cd awesome-karpathy
claude
```

Then just ask Claude Code to use either skill by name, or read `CLAUDE.md` for the engineering guardrails it will follow by default in this repo.

---

## Keeping this repo fresh

`scripts/sync_repos.py` is dependency-free (standard library `urllib`/`json` only). It hits the GitHub REST API for `karpathy`'s public repos and rewrites the curriculum table in the section above, between its two HTML comment markers.

```bash
python3 scripts/sync_repos.py
```

[`.github/workflows/sync.yml`](.github/workflows/sync.yml) runs this weekly and auto-commits any change in star counts or newly published repos.

## License

MIT — see [LICENSE](LICENSE). This repo is an independent index; it is not affiliated with Andrej Karpathy, and all linked repositories remain under their own respective licenses.
