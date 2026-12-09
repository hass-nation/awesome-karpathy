# Tier 4: Autonomous Agents, Utilities & Classic ML

Goal of this tier: see what gets built *on top of* a working LLM (Tiers 1–3) — agentic workflows, small practical tools, and a couple of classic pre-Transformer projects that are still useful reference points today. These repos are smaller and more independent than Tiers 1–3; read them in whatever order matches your interest.

Prerequisite: Tier 2 (`nanochat`) for the two agentic repos; no prerequisite for the standalone utilities.

See the live [curriculum table](../README.md#curriculum) for current star counts and links.

---

## 1. `autoresearch`

**Learning objectives**
- Understand what it means for an LLM to run a multi-step agentic workflow autonomously rather than respond to a single prompt.
- See how an LLM-based agent is composed on top of a model you could, in principle, have trained yourself with `nanochat`.

**Key files to read first**
1. The top-level pipeline/orchestration script — identify what loop or state machine drives the agent's multi-step behavior.
2. Wherever the LLM calls are made — compare the prompting approach here to a single `nanochat` inference call.

**Hands-on exercises**
- Diagram the control flow: where does the agent decide to continue vs. stop? What is the termination condition?
- Identify every place external state (files, search results, prior outputs) is fed back into the next LLM call, and why.

---

## 2. `llm-council`

**Learning objectives**
- Understand the "multiple models deliberate on one answer" pattern as a lightweight way to improve answer quality without additional training.
- See a small, complete multi-model orchestration app end to end.

**Key files to read first**
1. The orchestration/server entry point — find where multiple model calls are dispatched and how their outputs are combined.
2. The app's front-end or interface code, to see how council deliberation is presented to a user.

**Hands-on exercises**
- Identify the aggregation strategy (voting, synthesis by a judge model, etc.) and explain its tradeoffs versus just calling one model once.
- Swap in a different number of "council members" and observe the effect on latency and output quality.

---

## 3. `rendergit`

**Learning objectives**
- Understand a focused, single-purpose CLI tool: flatten an entire git repository into one static HTML page, built for humans or for feeding into an LLM context window.

**Key files to read first**
1. The main script — this is a `rendergit`-style single-file tool; read it top to bottom.

**Hands-on exercises**
- Run it against this `awesome-karpathy` repo itself and inspect the resulting HTML.
- Identify how it handles binary files, large files, or `.gitignore`d content, and whether that matches your expectations.

---

## 4. `reader3`

**Learning objectives**
- See a small, practical demonstration of reading long-form text (a book) together with an LLM.

**Key files to read first**
1. The main app entry point — identify how the book's text is chunked and fed to the model.

**Hands-on exercises**
- Point it at a public-domain book and observe how it handles a document far longer than one context window.

---

## 5. `arxiv-sanity-lite`

**Learning objectives**
- Understand a pre-Transformer-era (but still useful) recommendation approach: TF-IDF features + SVM classifiers, no neural net required.
- See a complete, small Flask web app for a real personal-productivity use case (surfacing relevant arXiv papers).

**Key files to read first**
1. The TF-IDF/SVM recommendation logic — identify where paper abstracts become feature vectors and how "similarity" is computed.
2. The Flask app routes — see how a classic ML model is served behind a minimal web UI.

**Hands-on exercises**
- Tag a handful of papers as "interesting" and inspect what the resulting recommendation list looks like, then explain why in terms of the TF-IDF features.
- Compare this classic ML approach's code size and dependency footprint against any Tier 1–2 neural approach to a similar "find me more like this" task.

---

## 6. `convnetjs`

**Learning objectives**
- Understand convolutional neural networks (pre-Transformer deep learning) implemented entirely in JavaScript, runnable in a browser tab with no backend.
- See that the same gradient-based learning principles from `micrograd` (Tier 1) apply to CNNs, just with a different operation set (convolutions, pooling).

**Key files to read first**
1. The core `Vol` (volume/tensor) and layer implementations — compare conceptually to `micrograd`'s `Value` class: both are the minimal data structure a whole library is built on.
2. One of the browser demo pages, to see training happen live with no server.

**Hands-on exercises**
- Open a classification demo in a browser and watch the loss decrease live; relate what you see to the `nn-zero-to-hero` training-dynamics lecture.
- Compare the backward-pass implementation of a convolution layer here to `micrograd`'s generic scalar backward — explain why CNNs need dedicated backward functions rather than composing from scalar ops.

---

## 7. `char-rnn`

**Learning objectives**
- Understand the pre-Transformer approach to the exact same task `makemore` (Tier 1) solves with an RNN/LSTM/GRU instead of attention.
- Read the companion essay, ["The Unreasonable Effectiveness of Recurrent Neural Networks"](https://karpathy.github.io/2015/05/21/rnn-effectiveness/), alongside the code.

**Key files to read first**
1. The core RNN/LSTM/GRU model definition (Torch/Lua).
2. The sampling script, to see text generation from a trained character-level model.

**Hands-on exercises**
- Compare this repo's recurrent approach to `makemore`'s `rnn`/`gru` model options directly — same task, same era of technique, different repo.
- Read the companion essay's qualitative examples (generated Shakespeare, C code, etc.) and relate them to what you'd expect from `makemore`'s transformer mode on the same data.

---

**Previous:** [← Tier 3 — Bare-Metal C & CUDA](03-c-and-cuda.md) · **Back to:** [README](../README.md)
