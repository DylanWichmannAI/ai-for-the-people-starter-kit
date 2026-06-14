# 2026-05-28 Rectification Log — the user's GitHub Repo Audit

## Trigger

user was furious that repos he sent across sessions were never cloned or tracked. He said:
> "I've sent you hundreds of GitHub repos but you say only 21 there."

## What coordinator Did Wrong

1. **"Research only" trap** — Created research prompts for Graphify, Nexus, Spec-kit but never cloned the code.
2. **Skill wrappers without repos** — `.agents/skills/supermemory/SKILL.md` existed but actual repo was not cloned.
3. **Temp inspection only** — `KeygraphHQ/shannon` inspected in `/tmp/` then discarded.
4. **No living inventory** — No master list of repos user sent vs repos user owns.
5. **Archiving without tracking** — `RightNow-AI/openfang` cloned into `coordinator-repo-intake` then moved to ARCHIVE.

## Sources Checked

| Source | What it is | GitHub URLs found |
|--------|-----------|-------------------|
| `link_archive_merged.json` | 171 URLs from IG DMs + Manus + user-direct | 3 (yt-dlp, goose) |
| Hermes session search | Transcripts mentioning github.com | graphify, nexus |
| Desktop `coordinator-repo-intake` | Historical intake folder | openfang |
| `.agents/skills/` | SKILL.md wrappers | supermemory (wrapper only) |
| `assistant-config-dir/skills/` | SKILL.md wrappers | graphify (wrapper only) |
| Git census (April 25) | All `.git` dirs on Mac | ~25 cloned repos |

## Repos Cloned During Rectification

| Repo | URL | Clone Path | Status |
|------|-----|-----------|--------|
| Graphify | safishamsi/graphify | `~/github-repo-intake/graphify` | Cloned, needs analysis |
| Nexus | nexi-lab/nexus | `~/github-repo-intake/nexus` | Cloned, needs analysis |
| Spec-kit | github/spec-kit | `~/github-repo-intake/spec-kit` | Cloned, needs analysis |
| Shannon | KeygraphHQ/shannon | `~/github-repo-intake/shannon` | Cloned, needs analysis |
| Supermemory | supermemoryai/agent gateway-supermemory | `~/github-repo-intake/agent gateway-supermemory` | Cloned, needs analysis |
| Goose | block/goose | `~/github-repo-intake/goose` | Cloned, needs analysis |

## Already Cloned (from April 25 census)

- NousResearch/hermes-agent → `~/.hermes/hermes-agent`
- NVIDIA/sandbox agent → `~/.sandbox agent/source`
- affaan-m/everything-claude-code → `~/everything-claude-code`
- outsourc-e/hermes-workspace → `~/hermes-workspace`
- msitarzewski/agency-agents → `~/.agent gateway/agency-agents`
- JuliusBrussee/caveman → `~/assistant-config-dir/plugins/marketplaces/caveman`
- thedotmack/claude-mem → `~/assistant-config-dir/plugins/marketplaces/thedotmack`
- nextlevelbuilder/ui-ux-pro-max-skill → `~/assistant-config-dir/plugins/marketplaces/ui-ux-pro-max-skill`
- openai/plugins → `~/.codex/.tmp/plugins`
- openai/skills → `~/.codex/vendor_imports/skills`
- AmrDab/clawd-cursor → `~/clawd-cursor`
- uluckyXH/OpenMOSS → `~/projects/openmoss`
- EverMind-AI/EverMemOS → `~/projects/evermemos`

## Archived (moved to ARCHIVE today)

- RightNow-AI/openfang → `Desktop/ARCHIVE/2026-Q2/coordinator-repo-intake/openfang`

## the user's Own Repos (8 active, 13 archived)

Active: agent gateway, claude-config, your-domain.example, dwai-ai-operator-setup-kit-product, local-machine-agent-system, codex-github-hygiene-project, everything-claude-code, hermes

Archived: test-orchestrator-claude, test-orchestrator-codex, agent gateway-autopilot, dwai-openmoss-config, vscode-github-mastery, dwai-agent gateway-config, dwai-agent-workspace, claude-autopilot, Claude, sandbox agent-staging, your-org-v2, client-deployer, legacy agent
