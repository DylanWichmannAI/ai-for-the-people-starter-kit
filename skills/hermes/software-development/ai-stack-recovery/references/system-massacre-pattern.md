# System Massacre Pattern
## Archive-Before-Deletion Workflow for the user's Stack

---

## When to Use

Use this when user decides to kill, decommission, or remove components from his AI stack: agents, skills, plugins, LaunchAgents, integrations, orgs, or entire subsystems.

**Do NOT use this for:**
- Temporary disablement (just flip `enabled: false` in config)
- Single-file cleanup (just archive the file)
- Approved surgical edits to active components (use `coordinator-review-closeout`)

---

## Prime Rule

**NEVER delete before archiving.** Every component that gets removed must have a complete, dated archive with a resurrection path. the user's stack has collapsed and recovered multiple times; today's "dead" component may be tomorrow's "let's rebuild that."

---

## Step-by-Step Workflow

### Phase 1: Complete Archive (BEFORE any deletion)

Create a dated archive folder:
```
~/Desktop/YYYY-MM-DD-system-massacre-archive/
```

Archive these categories:

| Category | What to Copy | Typical Source |
|----------|-------------|----------------|
| **Configs** | `agent gateway.json`, `jobs.json`, plugin configs | `~/.agent gateway/` |
| **Agent directories** | Full agent dirs including sessions, qmd, auth | `~/.agent gateway/agents/{id}/` |
| **Agent workspaces** | Memory, reports, SOUL.md files | `~/.agent gateway/workspace-{id}/` |
| **Skills** | All skill directories (even dead ones) | `~/.agent gateway/skills/` |
| **Plugins/Extensions** | Extension configs and manifests | `~/.agent gateway/extensions/` |
| **LaunchAgent plists** | Plist files (loaded or unloaded) | `~/Library/LaunchAgents/` |
| **Rosters/Documentation** | AGENTS.md, SOUL.md files, historical docs | Various workspace paths |

Use `cp -R` for directories, `cp` for files. Preserve mtimes when possible.

### Phase 2: Config Edits (BEFORE directory deletion)

Edit the live config to remove references BEFORE deleting the directories they point to. This prevents orphaned references if something goes wrong.

For `agent gateway.json`:
1. Remove agent from `agents.list[]`
2. Remove agent from `tools.agentToAgent.allow`
3. Remove agent from `main.subagents.allowAgents`
4. Remove bindings from `bindings[]`
5. Remove Telegram accounts from `channels.telegram.accounts`
6. Disable (don't delete) plugin entries in `plugins.entries`
7. Remove from `plugins.allow` list

For Hermes crons:
1. `cronjob list` to see current jobs
2. `cronjob pause` or `cronjob remove` as appropriate

### Phase 3: Directory Deletion

After config is clean:
1. `rm -rf` agent directories
2. `rm -rf` agent workspaces
3. `rm` plist files for LaunchAgents
4. Verify nothing remains: `ls`, `find`, `launchctl list`

### Phase 4: Runtime Verification

Confirm the cleanup worked:

```bash
# Verify agent gateway agents
python3 -c "import json; c=json.load(open('~/.agent gateway/agent gateway.json')); print([a['id'] for a in c['agents']['list']])"

# Verify LaunchAgents
launchctl list | grep -E "(agent gateway|sandbox agent|hermes)"

# Verify no orphaned workspaces
ls -la ~/.agent gateway/workspace-*

# Verify bindings
python3 -c "import json; c=json.load(open('~/.agent gateway/agent gateway.json')); print([b['agentId'] for b in c.get('bindings',[])])"
```

### Phase 5: Write Preservation Index

Create `PRESERVATION-INDEX.md` in the archive folder with these sections:

```markdown
# System Massacre Preservation Index
## YYYY-MM-DD

## What Happened Today
Brief summary of what was killed and why.

## Archive Location
Absolute path to the archive folder.

## Section 1: [Component Category]
### [Component Name]
**Status:** KILLED / ARCHIVED / PAUSED
**Full archive at:** `./path/in/archive/`
**What it did:** One-line description
**Why it was killed:** One-line reason

### To Resurrect
1. Copy archive back to live path
2. Re-add to config (quote exact config lines from pre-massacre snapshot)
3. Restart/reload service
4. Verify

**Cost warning:** If applicable ($/month, complexity, etc.)
```

Repeat for every component category (agents, skills, plugins, LaunchAgents, integrations, etc.).

### Phase 6: Update Master Evolution Archive

If the massacre removes agents or business ideas that were documented in the Evolution Archive (`user*.md`), update that document to reflect the new "Current State" section.

---

## Verification Checklist

- [ ] All configs archived before editing live config
- [ ] Live config edited before directories deleted
- [ ] All agent directories removed from `~/.agent gateway/agents/`
- [ ] All workspaces removed from `~/.agent gateway/workspace-*`
- [ ] All bindings cleaned from config
- [ ] All Telegram accounts cleaned from config
- [ ] All plugin entries disabled or removed
- [ ] All LaunchAgent plists removed from `~/Library/LaunchAgents/`
- [ ] Loaded agents confirmed via `launchctl list`
- [ ] Preservation Index written with resurrection instructions
- [ ] Evolution Archive updated if applicable

---

## Worked Example: 2026-05-27 Massacre

**Scope:** Kill legacy agent (51 agents), 3 relay agents, 21 dead skills, 5 squad chains, 11 LaunchAgents, Discord integration.

**Archive:** `~/Desktop/2026-05-27-system-massacre-archive/`

**What was archived:**
- `configs/agent gateway-pre-massacre.json` — complete config snapshot
- `configs/cron-jobs-pre-massacre.json` — cron state
- `agents/legacy agent-51-AGENT-ROSTER.md` — full legacy agent roster
- `agents/eocc-relay-archive/`, `dws-relay-archive/`, `dwa-relay-archive/` — complete agent dirs
- `agents/workspace-agents-archive/` — workspace agent definitions
- `agents/dormant-swarm-archive/` — early prototype specs
- `chains/squad-chains-pre-massacre.json` — chain definitions
- `skills/all-skills-archive/` — all 156 skill directories
- `plugins/all-extensions-archive/` — all extension configs
- `launchagents/removed-plists/` — 11 removed plist files

**What remained after cleanup:**
- agent gateway agents: main + daily only
- agent gateway crons: 3 (memory dreaming, interop import/export)
- Hermes crons: 15 (unchanged)
- LaunchAgents: 9 loaded (service plane only)
- Skills: 26 for main, 17 for daily (cleaned)

**Preservation Index:** `PRESERVATION-INDEX.md` with 10 sections covering all component categories and exact resurrection steps.

---

## When to Reuse

- Agent system collapse and rebuild
- Periodic pruning of dead weight
- Platform migration (leaving old platform, keeping archive)
- Security lockdown (removing exposed surfaces)
- Cost reduction (pausing/removing billed components)

## When NOT to Use

- Single-component temporary disable
- Live debugging (don't archive-then-debug; debug directly)
- Emergency security response (archive quickly, but archive first)
