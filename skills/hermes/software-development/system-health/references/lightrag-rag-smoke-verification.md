# LightRAG / RAG-Anything Smoke Verification

## Lesson

For the user's stack, a RAG ingestion smoke test is **not PASS** just because an insert/index function returns success or the API query endpoint returns HTTP 200. PASS requires the retrieval path to return the unique marker or expected context from the newly ingested document.

## PASS criteria

- LightRAG health endpoint is healthy/responding.
- Test uses a unique marker string for the run.
- Ingestion/index step reports success.
- Query endpoint returns HTTP 200.
- Query response includes the unique marker or unambiguous expected context from the ingested document.
- Report confirms red lines: no secret printing, no gateway/service restart, no social/email mutation.

## HOLD criteria

Classify as HOLD, not PASS, when any of these happen:

- API requires a key and the test did not authenticate yet.
- Watcher sees the file but retrieval cannot find the marker.
- Direct watcher/index adapter returns `indexed: true` but query says `No relevant context found`.
- The test only verifies storage/write path, not query retrieval.

## Safe debugging sequence

1. Use the configured API key path without printing secret values.
2. Insert a tiny markdown document with a unique marker and plain-language sentence.
3. Query for the exact marker and for the plain-language sentence.
4. If retrieval fails, inspect index/storage metadata and logs read-only.
5. Do **not** restart LightRAG/agent gateway/Hermes from coordinator; escalate if restart seems necessary.

## Reporting shape

Use:

```markdown
Status: PASS | HOLD | FAIL
Marker: <unique marker>
Ingest/index: <result>
Query HTTP: <status>
Retrieval confirmed: yes/no
Reason: <one sentence>
Red lines: no secrets printed, no service restart, no social/email mutation
```
