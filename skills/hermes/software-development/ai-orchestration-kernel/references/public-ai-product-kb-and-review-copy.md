# this public AI library product KB + review-copy pattern

Use when user asks to preserve product context beyond short-term memory, asks where product docs live, or asks for all digital-product documents copied somewhere for review.

## Context captured from 2026-05-09 product-lock session

user clarified that the AI Agent Starter Blueprint / Mac AI Operator Setup Kit is not a generic digital download. It is the commercial product born from months of rebuilding after system failures caused by unclear tool roles, cascade drift, divergent docs/config/prompts/memories/repos, weak owner gates, and agents acting without a stable source of truth.

Current canonical product lane:

- Product repo: `/path/to/your/workspace
- Product KB: `/path/to/your/workspace
- Website repo: `/path/to/your/workspace
- Review-copy folder pattern: `/path/to/your/workspace

Buyer-facing v0.2 stack:

- Hermes / coordinator
- Claude Code
- Codex
- VS Code
- GitHub
- NotebookLM Learning Pack

Explicit exclusion: no agent gateway buyer core.

## Product KB update pattern

When user says “update your knowledge base,” “this is bigger than memory,” or similar:

1. Update compact persistent memory only for the one-line durable anchor.
2. Write or update a durable KB markdown file under `.hermes/orchestration/`.
3. Link that KB from:
   - `CURRENT-BUSINESS-READINESS-PACKET.md`
   - `BUSINESS-READINESS-DOCTRINE.md`
   - `LESSONS.md`
   - the relevant class-level skill, usually `coordinator-orchestration-kernel`
   - current handoff
4. Run a secret-shape scan over touched KB/doctrine/skill files.
5. Report exactly what was updated and the future route rule.

Do not rely on chat memory alone for product mission/context.

## Desktop review-copy pattern

When user asks to copy product documents to Desktop for self-review:

1. Inventory source docs first.
2. Create a new Desktop review folder.
3. Preserve original folder paths under `PRODUCT-REPO-DOCUMENTS/`.
4. Copy coordinator/Hermes context docs under `coordinator-HERMES-KB-DOCS/`.
5. Generate:
   - `00-README-START-HERE.md`
   - `MANIFEST.csv` with original path, review path, bytes, sha256
6. Exclude:
   - `DIST/` generated ZIPs/checksums
   - `PRODUCT-OPS/local/` buyer/order ledgers
   - paid-delivery validation outputs
   - raw logs
   - temp extracts
   - `.git`
   - caches and pycache
   - non-document scripts/code unless explicitly requested
7. Verify:
   - manifest targets exist
   - no unlisted files except `MANIFEST.csv`
   - excluded paths absent
   - secret-shaped string scan returns 0

This is a review copy only. Durable edits belong in the source product repo.

## Pitfalls

- Do not treat the product as “just a ZIP.” The business meaning is part of the deliverable.
- Do not copy buyer PII/local ledgers into Desktop review folders.
- Do not include generated ZIPs unless user explicitly asks for artifacts too.
- Do not update the live website just because product documents are ready.
- Do not reintroduce agent gateway into buyer-facing v0.2 materials.
- Avoid a one-session narrow skill; this belongs under the orchestration/product-lane umbrella.
