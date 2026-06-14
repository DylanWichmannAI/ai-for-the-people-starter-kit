# Prompt Master Upstream Import Notes

Session source: user asked coordinator to inspect `https://github.com/nidhinjs/prompt-master` and install it into Hermes because coordinator is the layer that writes prompts for Codex/Claude Code.

## Import pattern

When importing an external Claude-style prompt skill into Hermes/coordinator:

1. Inspect the upstream repo in a temporary clone first.
2. Read `README.md`, `SKILL.md`, `references/`, and license before installing.
3. Run a count-only secret-pattern scan over the cloned files; report counts only.
4. Do not blindly clone Claude-specific instructions into Hermes. Adapt the skill for coordinator' role:
   - coordinator produces prompts.
   - Codex/Claude Code/agent gateway/legacy agent receive the finished prompt.
   - user safety doctrine still governs scope, red lines, validation, and stop conditions.
5. Preserve upstream source files under `references/` for audit/update comparison:
   - `references/upstream-SKILL.md`
   - `references/templates.md`
   - `references/patterns.md`
   - `references/LICENSE.md`
6. Add source metadata in frontmatter when available:
   - repo URL
   - inspected commit
   - upstream version
   - license
7. Patch obvious upstream copy/reference typos locally when they would confuse future use; note that they were local fixes.

## Hermes-specific decision

Prompt Master belongs in Hermes/coordinator by default for the user's workflow. Do not assume it also needs to be installed into Codex or Claude Code unless user explicitly asks; those tools normally just receive coordinator-generated prompts.

## Verification checklist

- `skill_view(prompt-master)` loads.
- Linked reference files load.
- Frontmatter has `name` and `description` and description is <= 1024 chars.
- No source references require raw secrets.
- The skill points back to upstream provenance.
