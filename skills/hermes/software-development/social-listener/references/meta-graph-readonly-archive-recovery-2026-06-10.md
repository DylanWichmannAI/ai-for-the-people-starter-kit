# Meta Graph read-only Instagram archive recovery — 2026-06-10

## Use case

user approved a read-only Meta Graph archive recovery for `@user` after the live agent gateway credential store contained Meta key names but blank values. The successful route used an explicitly approved old backup credential for a probe-only check first, then a full GET-only media pagination run.

## Durable pattern

1. Treat live credential blanks as HOLD by default.
2. Require an explicit phrase before touching old backup credentials, even for read-only Graph GETs.
3. Run probe-only first and verify:
   - Graph account/user identity matches the intended Instagram account.
   - Permissions are sufficient for `GET /{ig-user-id}/media`.
   - No token values are printed.
   - No credential is copied/restored into the live `.env`.
4. Full run stays GET-only:
   - paginate `/media` until Graph cursor ends;
   - write raw Graph data with media URLs only under a private/raw directory;
   - write sanitized public JSON/CSV metadata separately;
   - no comments, DMs, likes, follows, posting, profile changes, or browser login.
5. Verify artifacts after writing:
   - public JSON/CSV row counts match;
   - raw private row count matches public count;
   - script/API error count is zero;
   - credential-value scan reports no token/secret values in public artifacts or reports;
   - target account identity appears in the report without exposing credential values.
6. If Meta's account `media_count` differs from returned pagination count, do not force the result to match. Re-run with a smaller page size and compare against any available public fallback sample. If the count remains lower with clean pagination/no errors, report the gap as `not returned by Graph edge`, not as failure or completion.

## Result shape from this session

- Target: `@user`
- Graph account ID verified before full archive.
- Meta reported media count: 572.
- Graph `/media` pagination returned: 563.
- Smaller page-size rerun also returned 563.
- Public fallback sample posts were already included.
- Final verdict: PASS with caveat; 9 items were not returned by the Graph edge.

## Pitfalls

- Do not auto-use `*.bak-disconnect-*` or other backup tokens because they are “read-only enough.” The approval phrase is the gate.
- Do not restore old backup values into live config to make a script work. Pass via a controlled read-only runner/environment and keep live `.env` blank if it started blank.
- Do not print token values in logs, reports, prompts, or reviewer evidence.
- Do not call a Graph count mismatch `572/572` just because `media_count` says 572. The archived count is the number returned by clean pagination.
- Do not turn a read-only archive into engagement collection or account mutation. Comments/DMs/likes/follows/posts remain separate explicit gates.
