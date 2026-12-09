# Tier 2: GPT From Scratch

Goal of this tier: understand and be able to modify a real GPT implementation — attention, the Transformer block, the training loop — and see what it takes to turn that into an actual chat assistant.

Prerequisite: Tier 1, especially `minbpe` (tokenization) and the `nn-zero-to-hero` GPT lecture.

See the live [curriculum table](../README.md#curriculum) for current star counts and links.

---

## 1. `minGPT`

**Learning objectives**
- Read a complete, minimal GPT model definition (attention + MLP + residual blocks) in one file.
- Understand causal self-attention: why future tokens are masked, and how multi-head attention is just several attention computations concatenated.
- Understand the separation between the model (`model.py`) and the generic training loop (`trainer.py`).

**Key files to read first**
1. `mingpt/model.py` — `CausalSelfAttention`, then `Block`, then `GPT`. This is the canonical minimal GPT.
2. `mingpt/trainer.py` — a generic, model-agnostic training loop.
3. `demo.ipynb` — a tiny end-to-end example (sorting a sequence of numbers) that makes the whole pipeline concrete.

**Hands-on exercises**
- Count the number of parameters in a `GPT` config by hand from `n_layer`, `n_head`, `n_embd`, and `vocab_size`, then verify against `model.get_num_params()`.
- Remove the causal mask from `CausalSelfAttention` and train on the sorting task from `demo.ipynb` — explain why the model now cheats and what that teaches about why the mask exists.
- Use `karpathy-tutor` on `CausalSelfAttention.forward` to walk through the `q, k, v` split and the attention matrix shapes step by step.

---

## 2. `nanoGPT`

**Learning objectives**
- Understand what changes between a "minimal, readable" GPT (`minGPT`) and a "fast, actually used for real training" GPT (`nanoGPT`): fused kernels, `torch.compile`, mixed precision, efficient data loading.
- Reproduce GPT-2 on a small dataset and read a real training/validation loss curve.
- Understand the note in the `nanoGPT` README: it is now superseded by `nanochat` for anyone wanting the latest approach — read it for clarity, not as the state of the art.

**Key files to read first**
1. `model.py` — compare directly against `minGPT`'s `model.py`; nearly the same architecture, optimized implementation.
2. `train.py` — the real training loop: gradient accumulation, learning rate schedule, checkpointing.
3. `config/train_shakespeare_char.py` — the smallest, fastest config to actually run end to end on a laptop/single GPU.

**Hands-on exercises**
- Run the `train_shakespeare_char` config to completion and sample from the resulting model with `sample.py`.
- Diff `model.py` against `minGPT/model.py` and list every change that exists purely for speed (not correctness).
- Modify the learning rate schedule in `train.py` and compare the resulting loss curve.

---

## 3. `nanochat`

**Learning objectives**
- Understand the full modern LLM pipeline beyond just pretraining: tokenization, pretraining, supervised fine-tuning, and a usable chat interface — "the best ChatGPT $100 can buy."
- See how the pieces from Tiers 1–2 (`minbpe`-style tokenization, a GPT model, a training loop) compose into something end-user-facing.
- Understand the practical engineering of running this on a budget: single-node, cost-aware training.

**Key files to read first**
1. The repo README's pipeline diagram/script list — identify the stages (tokenize → pretrain → finetune → serve) before reading any single file.
2. The tokenizer training script — compare directly against `minbpe` from Tier 1.
3. The chat/inference serving code — this is the part with no equivalent in `nanoGPT`.

**Hands-on exercises**
- Map every stage in `nanochat`'s pipeline back to the specific Tier 1/2 repo that taught the underlying technique (tokenizer → `minbpe`, model → `nanoGPT`/`minGPT`).
- Identify, from the README's cost/budget numbers, which stage of training consumes the most compute, and reason about why.
- Use `minimal-rewrite` on any one training-pipeline script you've written yourself, using `nanochat`'s stage-separation as the reference for how little glue code should sit between stages.

---

**Previous:** [← Tier 1 — Foundations](01-foundations.md) · **Next:** [Tier 3 — Bare-Metal C & CUDA →](03-c-and-cuda.md)
