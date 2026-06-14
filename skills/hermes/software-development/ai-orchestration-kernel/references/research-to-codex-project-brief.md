# Research-to-Codex Project Brief Pattern

Use when user sends a social/research screenshot or idea and asks for research before a response, especially when the output should become a future Codex/legacy agent project rather than immediate execution.

## Session-derived pattern

Example trigger: Instagram carousel about Lottery Ticket Hypothesis / pruning claiming “delete 90% of a neural network without losing accuracy,” followed by user saying the training side should become its own legacy agent/Codex project.

## Required handling

1. **Name active lane first**
   - If another lane is active, preserve it.
   - Park the new research/project as a future lane unless user explicitly switches lanes.

2. **Research before verdict**
   - Use current sources where the claim can materially change the answer.
   - Prefer primary papers/docs over social captions.
   - For ML claims, check: original paper, follow-up/caveat paper, practical framework/hardware docs.

3. **Separate inspiration from operational truth**
   - State what the screenshot/claim is pointing at.
   - State what is true.
   - State what is overstated or unsafe to operationalize.
   - Translate into user implications.

4. **Convert to project shape, not immediate mutation**
   - If the domain is new and long-lived, make it a standalone Codex/legacy agent project concept.
   - Produce: project name, purpose, P0/P1/P2 backlog, validation gates, red lines.
   - Do not run cleanup, installs, downloads, training, or disk mutations unless separately approved.

## ML/pruning claim caveats captured

Lottery Ticket / pruning claims should be phrased carefully:

- Real basis: Frankle & Carbin’s Lottery Ticket Hypothesis and magnitude-pruning literature show dense networks can contain sparse subnetworks that train to comparable accuracy in some settings.
- Important catch: classic workflows often require dense training first, pruning, and reset/rewind to original initialization or early checkpoint.
- Do not claim “90% pruning = 90% less RAM,” “90% pruning = 10x faster,” or “this makes local training feasible” without measured proof.
- Unstructured sparse masks may save disk only if stored sparsely; they may not speed up inference/training unless the runtime/hardware has matching sparse kernels.
- Apple Silicon/MLX/PyTorch feasibility must be verified against current docs and actual hardware behavior, not assumed from NVIDIA sparse tensor-core claims.

## Useful source anchors from the session

- Frankle & Carbin, “The Lottery Ticket Hypothesis: Finding Sparse, Trainable Neural Networks” — arXiv:1803.03635
- Han et al., “Learning both Weights and Connections for Efficient Neural Networks” — arXiv:1506.02626
- Frankle et al., “Stabilizing the Lottery Ticket Hypothesis” — arXiv:1903.01611
- Blalock et al., “What is the State of Neural Network Pruning?” — arXiv:2003.03033
- SparseGPT — arXiv:2301.00774
- Wanda pruning — arXiv:2306.11695
- LoRA — arXiv:2106.09685
- QLoRA — arXiv:2305.14314
- Gradient checkpointing / sublinear memory — arXiv:1604.06174
- NVIDIA Ampere structured sparsity: 2:4 sparsity, sparse tensor cores; do not generalize to arbitrary unstructured 90% sparsity or Apple Silicon.
- PyTorch pruning tutorial: pruning reparameterizes tensors with `weight_orig` + mask; zeros alone are not necessarily compressed/faster.
- PyTorch checkpoint docs: activation checkpointing trades compute for memory by recomputing unsaved tensors.
- MLX docs: check current `block_masked_mm`, unified memory, LoRA examples, and actual supported sparse/block patterns before recommending Mac sparse acceleration.

## Output format user liked here

Terse, structured, Telegram-friendly:

```text
ACTIVE LANE
CURRENT FINISH LINE
THIS DOES/DOES NOT CHANGE LANE

What I see
Research verdict
Practical implication for your local machine / secondary machine
Important-list item
Future Codex project brief
Best one-line interpretation
```

Avoid long tables in Telegram; use labeled bullets.
