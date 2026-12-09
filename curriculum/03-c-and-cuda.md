# Tier 3: Bare-Metal C & CUDA

Goal of this tier: see that a GPT is not inherently a PyTorch program — it's math and memory layout, and both can be implemented directly in C and CUDA with zero framework dependencies. This tier is as much about understanding *why* frameworks exist as it is about living without them.

Prerequisite: Tier 2, especially `nanoGPT` (you need to already know what the forward/backward passes compute before reading them in C).

See the live [curriculum table](../README.md#curriculum) for current star counts and links.

---

## 1. `llama2.c`

**Learning objectives**
- Understand LLM *inference* (not training) as a sequence of matrix-vector multiplies with no autodiff needed.
- Read a complete Transformer forward pass expressed in plain C with manual memory management — no tensors, no autograd, just arrays and loops.
- Understand model weight loading as reading raw bytes into structs, and why that requires matching the exact serialization format.

**Key files to read first**
1. `run.c` — the entire inference engine: weight loading, the Transformer forward pass (`forward()`), and sampling. This is the one file that matters.
2. The `Config` struct near the top — every architectural hyperparameter (layers, heads, dim) as plain fields, no config framework.
3. `export.py` — the Python-side script that serializes a trained PyTorch model into the raw binary format `run.c` reads. Read this to understand the C side's assumptions.

**Hands-on exercises**
- Compile and run `run.c` on the provided small model checkpoint; measure tokens/sec.
- Find the matrix multiply function and identify where it is the computational bottleneck; compare against `matmul`'s role in `nanoGPT`'s `model.py`.
- Trace how `Config` field order in the C struct must exactly match the byte layout written by `export.py` — change the order in one and not the other, observe the resulting garbage output, and explain why.
- Use `karpathy-tutor` on the `forward()` function to walk through attention computed with raw pointer arithmetic instead of tensor ops.

---

## 2. `llm.c`

**Learning objectives**
- Understand LLM *training* (forward + backward + optimizer step) in raw C/CUDA — the natural next step after `llama2.c`'s inference-only scope.
- See how backprop (Tier 1's `micrograd`, but for a whole Transformer) is implemented as explicit, hand-written gradient-computation functions instead of an autograd engine.
- Understand why CUDA kernels exist: the same computation as the CPU version, restructured for massively parallel execution.

**Key files to read first**
1. `train_gpt2.c` — start with `matmul_forward` and `attention_forward`, then find their corresponding `_backward` functions and compare forward vs. backward structure directly.
2. `train_gpt2.cu` — the CUDA version of the same training loop; compare one kernel (e.g. `layernorm_forward`) against its CPU counterpart in `train_gpt2.c`.
3. The top-level `main()` training loop in either file — notice it mirrors `nanoGPT/train.py`'s structure (load data, forward, backward, optimizer step, repeat) despite having none of PyTorch underneath it.

**Hands-on exercises**
- Pick one operation (e.g. layer norm) and read its forward and backward functions side by side; write out by hand which backward-pass computation corresponds to which chain-rule term from the forward pass.
- Compile and run the CPU training loop on the small provided dataset; then compare against the CUDA version's throughput if a GPU is available.
- Compare `attention_backward` here against `micrograd`'s generic `_backward` closures from Tier 1 — explain concretely why a hand-fused C function exists here instead of composing from smaller generic ops.

---

**Previous:** [← Tier 2 — GPT From Scratch](02-gpt-from-scratch.md) · **Next:** [Tier 4 — Agents & Tools →](04-agents-and-tools.md)
