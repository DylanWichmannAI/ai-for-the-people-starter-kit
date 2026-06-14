# Exhaustive GitHub Repo Inventory Methodology

> Session: 2026-05-28 rectification audit
> Result: Found 37 unique repos across 10 sources (only 7 cloned)

---

## Regex Pattern

```python
import re
repo_pattern = re.compile(r'https?://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)')
```

Normalization rules:
- Strip `.git` suffix
- Strip trailing dots
- Skip noise owners: `sponsors`, `chalk`, `microsoft`, `nodejs`, `npm`, `pypa`, `psf`, `python`, etc.
- Skip noise names: `issues`, `pull`, `stargazers`, `actions`, `settings`, etc.
- Skip placeholders: URLs containing `your-org`, `your-name`, `yourusername`, `someone`, `user/repo`

---

## Source-by-Source Extraction

### 1. Session transcripts (Hermes)
```python
session_search(query="github.com OR \"github.com\"", limit=10, sort="oldest")
```
Then scroll with `around_message_id` to capture full context.

### 2. IG DMs (`ig_self_dms_raw.json`)
```python
import json
with open('/path/to/your/workspace') as f:
    data = json.load(f)
# Recursively walk dicts/lists, search fields: text, text_translation, caption_text
```

### 3. Link archive (`link_archive_merged.json`)
```python
with open('/path/to/your/workspace') as f:
    data = json.load(f)
# Each entry has: url, source, caption_preview
# Filter sources: user_direct, manus_*, ig_self
```

### 4. Manus transcripts (`~/Downloads/manus-*.md`)
```python
import os
for fname in os.listdir('/path/to/your/workspace'):
    if fname.startswith('manus-') and fname.endswith('.md'):
        with open(...) as f:
            content = f.read()
        # regex scan
```

### 5. Research docs
- `~/Documents/AI-Repo-Research-*.md`
- `~/Downloads/DREAM_TEAM.md`
- `~/Downloads/FULL_INVENTORY.md`

### 6. Evaluation projects (`~/Desktop/ARCHIVE/`)
Search for `github.com/owner/repo` in:
- `CONTEXT.md`
- `REPORTS/*.md`
- `EVIDENCE/*.log`
- `TASKS.md`

### 7. Prompts and handoffs
```python
# ~/.agent gateway/prompts/
# ~/.agent gateway/handoff/
os.walk(path) for .md files, regex scan
```

### 8. Claude Code history
```python
# ~/assistant-config-dir/projects/
# ~/assistant-config-dir/plans/
# ~/assistant-config-dir/file-history/
```

### 9. Physical clones
```python
# ~/github-repo-intake/
for entry in os.listdir(path):
    if os.path.exists(os.path.join(path, entry, '.git')):
        # verified clone
```

### 10. VS Code / Git logs
```python
# ~/Library/Application Support/gk/repoMapping.json
# ~/Library/Application Support/Code/logs/*/exthost/vscode.git/Git.*.log
```

---

## Deduplication & Normalization

After extraction from all sources:
1. Normalize each URL (strip `.git`, trailing dots, lowercase)
2. Deduplicate
3. Categorize by source (IG DMs, Manus, Research, etc.)
4. Check clone status: `git remote -v` in each candidate directory
5. Produce canonical inventory file

---

## Canonical Inventory Output Format

```markdown
# the user's Canonical GitHub Repo Inventory

| # | Repo | Category | Source | Clone Status | Relevance |
|---|------|----------|--------|--------------|-----------|
```

Save to: `~/github-repo-intake/user.md`

Update when:
- user sends a new repo
- Clone status changes
- Relevance assessment updates

---

## Known Repo Categories

| Category | Examples |
|----------|----------|
| RAG / Knowledge Graph | LightRAG, RAG-Anything, graphify |
| Local Agent | block/goose |
| AI Gateway | KeygraphHQ/shannon |
| Spec-Driven Dev | github/spec-kit |
| Secret Management | Infisical/infisical |
| GUI Automation | simular-ai/Agent-S |
| Video | remotion-dev/remotion |
| File Sync | syncthing/syncthing |
| Media Download | yt-dlp/yt-dlp |
| MCP Server | firecrawl, playwright, perplexity, glif, infisical-mcp |
| Agent Personalities | msitarzewski/agency-agents |
| Local AI | RightNow-AI/openfang |
| Historical / Archive | legacy agentai/legacy agent, NVIDIA/sandbox agent |
| user Infrastructure | agent gateway/agent gateway |
| Unknown (IG saves) | boneyard, apfel, paseo, openscreen, claw-code |
