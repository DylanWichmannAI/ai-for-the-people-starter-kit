# LLM Provider Reality and Secret-Redaction Gate

Use this when a newly cloned AI app/admin console is piloted with provider credentials (Kimi/Moonshot, OpenAI-compatible APIs, OpenRouter, local vLLM/Ollama, etc.).

## Why this exists

During the Odysseus pilot, the app reached Moonshot/Kimi successfully, but provider readiness split into multiple outcomes:

- model-listing probe reached `/models` and failed with auth-style status;
- chat/generation probe reached `/chat/completions` and failed with quota/billing status;
- the app itself was operational enough to call the provider;
- upstream error bodies/logs included sensitive account/key-like identifiers.

The durable lesson: **provider failure is not automatically app failure**, and **provider error bodies can leak secrets even when the app never prints the configured key directly**.

## Required probe sequence

1. **List configured endpoints without secrets**
   - Record provider label, base URL host/path shape, selected model, enabled/disabled state, and whether an API key exists.
   - Never print full API keys, bearer tokens, org IDs, account IDs, webhook tokens, session cookies, or connection strings.

2. **Probe model listing separately**
   - `/models` or provider equivalent proves base URL/key can reach the provider.
   - Statuses like 401/403 point at key/auth/access.

3. **Probe tiny generation separately**
   - `/chat/completions` or equivalent proves quota/billing/model invocation actually works.
   - Status 429 can mean rate limit, quota, account suspension, or insufficient balance.
   - Treat generation failure as a **provider/account/billing blocker** if the app reaches the upstream endpoint cleanly.
   - Treat provider-specific payload rejection as an **app/request-compatibility blocker**, not a billing blocker. Example: after Moonshot balance was fixed, `kimi-k2.6` still failed with `invalid temperature: only 1 is allowed for this model`; the next action was to patch/configure temperature handling, not keep diagnosing quota.

4. **Only then probe tool/function calling**
   - Tool-call support is meaningless until basic generation works.
   - If generation is blocked, mark tool-call probe as `DEFERRED_PROVIDER_BLOCKED`, not app failure.

5. **Redact upstream errors before report/log capture**
   - Provider error JSON can include org/account/key-like handles.
   - Before putting errors in chat, reports, tests, or fixtures, redact:
     - `sk-*`, `ak-*`, `xox*`, bearer strings;
     - org/account IDs;
     - tokens inside angle brackets;
     - webhook/API/session tokens.

## Test-fixture rule

If a bug requires tests for redaction, use fake obvious dummy literals, never live strings copied from logs.

Good:

```text
org-FAKEEXAMPLE000000000000
ak-FAKEEXAMPLE000000
sk-FAKEEXAMPLE000000
```

Bad:

```text
real provider org id from log
real API key prefix/suffix from log
real webhook token
```

## Reporting language

Use this distinction:

- **App blocker:** server cannot call configured endpoint, wrong route shape, bad request payload, UI cannot persist endpoint, app throws before upstream call.
- **Provider blocker:** upstream returns 401/403/429/5xx after app reaches provider; likely key/access/quota/billing/provider outage.
- **Unknown:** no logs/probes prove whether request reached provider.

## Promotion gate

For privileged AI workspace repos, promotion beyond contained pilot requires:

- provider listing and tiny generation both green, or explicit decision to use another provider;
- no secret-bearing upstream details in UI/report/log snippets;
- diff scan confirms no real secrets were copied into tests or status files;
- any redaction patch is covered by tests and rerun before final packet.
