# Control-Plane Artifact Review Notes

Use for low-risk doctrine/control-plane builds where Codex/Claude created schemas, Markdown, eval fixtures, or validator scripts under an approved project folder.

## Review pattern

1. Verify project root exists.
2. Build the approved artifact list from the approval gate.
3. Enumerate actual files under the project.
4. Compare approved vs actual paths case-sensitively, even on macOS.
   - macOS may resolve `TEMPLATES/memory-card.md` to `templates/memory-card.md` while a Linux/case-sensitive environment will not.
   - Treat casing mismatches as non-blocking only if local validation passes and the artifact is not being committed or moved cross-platform yet.
5. Run deterministic checks:
   - project validator
   - `python3 -m py_compile` for Python validators/scripts
   - JSON schema parse
   - JSONL fixture parse/count
6. Run non-printing secret-pattern scan over created artifacts only. Report count/path/pattern, never matched values.
7. Read enough of the key docs to verify doctrine substance, especially:
   - raw local context is evidence, not training data
   - deny-by-default source taxonomy
   - Red sources stop with path/class/count only
   - P1 requires exact path approval before any external reads
8. Return `PASS`, `FAIL`, or `INCONCLUSIVE` with one next safe action.

## Safe next-step rule

After P0 scaffold acceptance, the next step should usually be a P1A approval plan, not source ingestion:

- propose candidate source paths/families
- classify Green/Yellow/Red/Unknown
- define read method and redaction plan
- stop for coordinator review before any outside-project reads

Do not jump directly to embeddings, vector DBs, model downloads, fine-tuning, transcript scans, or home-directory scans.
