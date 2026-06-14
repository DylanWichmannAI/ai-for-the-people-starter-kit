# Known-limit wait gate — 2026-06-12

## Trigger

During a this public AI library autonomous product build/test loop, the Claude CLI stage failed with a known account/session limit:

```text
You've hit your session limit · resets 8:10pm (Africa/Johannesburg)
```

coordinator initially treated nearby cron/profile auth noise as the thing to fix and told user to reauth/rerun. user corrected the workflow:

```text
No bro. Wait till the Claude limit resets
```

## Durable lesson

A known provider/tool session limit with a stated reset time is not the same class of blocker as missing credentials or broken auth. Do not distract user with unrelated reauth steps when the active lane is simply waiting for a timed reset.

## Correct pattern

1. Identify the active blocker precisely: known reset-time limit vs auth/config failure vs hard implementation failure.
2. If the blocker has a clear reset time, wait it out instead of repeatedly retrying or asking user to reauth.
3. Pause noisy recurring watchdogs if they would fire before the reset and waste attempts/spend.
4. Schedule one bounded one-shot shortly after the reset to resume/trigger the lane.
5. Preserve the state machine stage; failed limit attempts should not advance the build/review chain.
6. Report tersely: what was paused, when retry is armed, and red lines preserved.

## Evidence shape

A good response after correction looked like:

- paused only the this public AI library watchdog
- scheduled a one-shot at reset + small buffer
- resumed and triggered the existing watchdog after reset
- kept the current stage (`claude_fix_after_goose`)
- explicitly preserved red lines: no reauth, no gateway restart, no deploy/social send

## What not to save as a rule

Do not encode “Claude is blocked” or “Codex auth is missing” as durable facts. Those are environment/session states. The durable rule is the orchestration pattern: when the active blocker is a known timed limit, wait/schedule around the reset instead of chasing unrelated fixes.
