# External Claude Code Command Pack Review Pattern

Session learning from the user's local machine, 2026-05-13. Source was a Google Drive ZIP containing Claude Code slash commands/scripts for an autonomous "mega cycle" system.

## Safe intake

- Strip and do not echo tracking/token query parameters from shared links. Use stable file IDs or sanitized URLs only.
- Download to `/tmp` or another quarantine directory.
- List archive contents before extraction.
- Extract with path traversal protection: reject absolute paths and `..` components.
- Do not execute installers, shell scripts, Node scripts, hooks, or generated commands during review.
- Do not write into `assistant-config-dir/`, user crontab, LaunchAgents, or project config from the review lane.

## Audit checks

Look for:

- scheduler mutation: `crontab`, scheduled tasks, systemd, LaunchAgents, cron writes;
- secrets/auth surfaces: `.env`, tokens, API keys, cookies, browser profiles;
- service/process control: restarts, kills, daemon management;
- destructive file ops: broad `rm`, recursive deletes, chmod/chown;
- network fetch/install paths: curl-pipe-bash, npm installs, package managers;
- Claude Code command assumptions: slash commands that self-schedule, recursively wake up, or bypass approval gates.

Use a second-opinion Claude Code read-only review when useful, but restrict it to analysis/reporting. Do not let Claude install the pack.

## Adaptation route

For the user's local machine, raw autonomous command packs should usually become a safe adapter:

- convert useful doctrine into project-local commands only after approval for `assistant-config-dir/commands` writes;
- remove self-scheduling and native crontab behavior;
- keep scheduling under Hermes/coordinator cron governance;
- preserve red lines: no pushes, restarts, provider/account mutations, DNS/payment/social/email changes, or credential reads unless explicitly approved;
- write a review report plus paste-ready Claude Code prompt instead of installing directly.

## Output artifacts

- report: what was inspected, hash/provenance, useful ideas, red flags, recommended safe route;
- prompt: an approved-plan-mode or execute-mode Claude Code handoff with exact files, no raw installer execution, and validation gates.
