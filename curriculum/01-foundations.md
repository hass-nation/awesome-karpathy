# Tier 1: Foundations

Goal of this tier: understand backpropagation and autoregressive language modeling well enough to implement either from memory. Everything in Tiers 2–4 is a bigger, faster version of the ideas here.

See the live [curriculum table](../README.md#curriculum) for current star counts and links.

---

## 1. `micrograd`

**Learning objectives**
- Understand what a computational graph is and how it's built implicitly by operator overloading.
- Understand reverse-mode automatic differentiation (backprop) as repeated application of the chain rule over that graph.
- Understand why gradients accumulate (`+=`, not `=`) at nodes with multiple consumers.

**Key files to read first**
1. `micrograd/engine.py` — the entire autograd engine: the `Value` class, its operators, and `.backward()`. Read this before anything else. It is the whole idea in ~100 lines.
2. `micrograd/nn.py` — `Neuron`, `Layer`, `MLP` built on top of `Value`. Notice there is no autograd code here at all — it's pure composition of `Value` objects.
3. `demo.ipynb` — seeing it train on a toy dataset end to end.

**Hands-on exercises**
- Trace `(a * b + c).backward()` by hand on paper for scalar `a, b, c`, then verify your hand-computed gradients match `a.grad`, `b.grad`, `c.grad`.
- Add a new operation (e.g. `tanh` if missing, or `exp`) to `Value`, implementing both `forward` and the local gradient in `_backward`.
- Delete the topological sort in `backward()` and replace it with a naive recursive call. Break a diamond-shaped graph (a value used twice) on purpose, observe the wrong gradient, then explain why ordering matters.
- Use `karpathy-tutor` to walk through `Value.__mul__` and `.backward()` line by line.

---

## 2. `nn-zero-to-hero`

**Learning objectives**
- See backprop (from `micrograd`) scale up to real tensor code in PyTorch.
- Understand why language modeling is "just" next-token prediction, from bigrams through MLPs to Transformers.
- Build working intuition for training dynamics: loss curves, learning rate, initialization, batch norm.

**Key files to read first**
1. The lecture list in the repo README, in order — this is a video+notebook course, not a library. Watch "The spelled-out intro to neural networks and backpropagation" first; it rebuilds `micrograd` live.
2. The `makemore` lecture notebooks, parts 1–5 — these are the actual precursor to the standalone `makemore` repo below.
3. "Let's build GPT: from scratch, in code, spelled out" — bridges directly into Tier 2.

**Hands-on exercises**
- Re-derive and re-type the bigram language model from the first `makemore` lecture without looking at the notebook, then check your version against it.
- After the batch norm lecture, break training by removing batch norm from a deep MLP and observe what happens to the loss curve.

---

## 3. `makemore`

**Learning objectives**
- Implement an autoregressive character-level model end to end: data loading, model, training loop, sampling.
- Understand the progression from a count-based bigram model → MLP → RNN → Transformer, all solving the same task.

**Key files to read first**
1. `makemore.py` — the whole pipeline in one file. Read top to bottom once before touching it.
2. The `--help` output / argument parser, to see which model variants (`bigram`, `mlp`, `rnn`, `gru`, `bow`, `transformer`) are available in one script.

**Hands-on exercises**
- Train the `bigram` model on `names.txt`, then the `transformer` model, and compare sample quality and training time.
- Add a new name to `names.txt` that doesn't fit the training distribution's style (e.g. all-consonant), retrain, and see whether the model still generates plausible names.
- Swap the sampling temperature and observe the tradeoff between novelty and well-formedness in generated names.

---

## 4. `minbpe`

**Learning objectives**
- Understand why language models operate on subword tokens, not characters or whole words.
- Implement Byte Pair Encoding: iteratively merging the most frequent adjacent byte/token pair.
- Understand the training/inference split for a tokenizer (`train` builds merges; `encode`/`decode` use them).

**Key files to read first**
1. `minbpe/base.py` — the `Tokenizer` base class interface.
2. `minbpe/basic.py` — the simplest possible BPE implementation; read this fully before the GPT-2-style regex-based version.
3. `minbpe/regex.py` — adds the GPT-2/GPT-4 text-splitting pattern on top of `basic.py`.

**Hands-on exercises**
- Train a `BasicTokenizer` on a small custom text file with `vocab_size=300`, then print the learned merges in order — identify which merge corresponds to a common word fragment.
- Encode a string, decode it back, and confirm round-trip correctness; then feed it a string containing a character not seen during training and see what happens.
- Compare token counts for the same sentence between your trained tokenizer and `regex.py`'s GPT-4 pattern — explain why they differ.

---

**Next:** [Tier 2 — GPT From Scratch →](02-gpt-from-scratch.md)
