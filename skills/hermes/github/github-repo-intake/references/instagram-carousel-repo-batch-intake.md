# Instagram Carousel Repo Batch Intake

Use when user sends Instagram carousel links containing GitHub repo screenshots or says to "check these repos out too."

## Durable workflow

1. Treat the Instagram post as a source, not the repo itself.
   - Inspect the requested `img_index` and adjacent carousel items when the post is clearly a repo list.
   - Use browser vision when the accessibility tree does not expose the image text.
   - If a repo name is visible but owner is not, resolve with GitHub search / `gh repo view` / web search before cloning.

2. Clone persistent copies before analysis.
   - Canonical root: `/path/to/your/workspace
   - Shallow/blobless clone as appropriate.
   - No installs, postinstall scripts, MCP wiring, provider config, gateways, crons, or public exposure during intake.

3. Build a lightweight metadata table before verdicts.
   - owner/repo, stars, license from actual root license file, language, last push, files/size, README purpose, important manifests.
   - Root license can disagree with GitHub metadata; read the file when commercial/this public AI library reuse matters.

4. Evaluate as a batch, not only one-by-one.
   - Identify top immediate value.
   - Identify "adopt selective/reference" repos.
   - Identify HOLD/distraction/runtime-risk repos.
   - Name the first contained pilot and the red lines for each candidate.

5. Write two outputs.
   - Update `/path/to/your/workspace in the same session, with backup first.
   - Put a user Markdown report under `/path/to/your/workspace>-instagram-repo-intake/` so he can open it.

## Verdict patterns from 2026-06-04 batch

- Local code intelligence / sandbox substrate: usually **ADOPT CANDIDATE / PILOT FIRST**, not immediate global install.
- Big skill libraries: usually **ADOPT SELECTIVE**, never bulk import everything.
- Cross-harness operator systems: usually **HOLD / EXTRACT PATTERNS** when they overlap coordinator/Hermes doctrine.
- Content generators: usually **HOLD / CONTAINED CONTENT PILOT ONLY**; no social posting automation.
- Non-commercial licenses: **HOLD / PERSONAL REFERENCE ONLY** for this public AI library/product reuse.

## Useful closeout shape

- "Done. Cloned/evaluated. Inventory updated. Report on Desktop."
- Then 5-8 bullets of best/hold verdicts.
- Then exact next route: first pilot, second pilot, red lines.
