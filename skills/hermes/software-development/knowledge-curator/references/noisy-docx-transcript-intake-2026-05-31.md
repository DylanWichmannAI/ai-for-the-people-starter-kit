# Noisy DOCX Transcript Intake Pattern — 2026-05-31

Use when user uploads DOCX meeting notes, transcripts, Onscript/Genspark/voice-note exports, or messy multi-speaker conversation files for coordinator to digest.

## Trigger

user sends a document/transcript and gives caveats like:

- the transcript is a mess;
- labels say `Unknown`, `Speaker 1`, `Speaker 2`;
- the app merged two people with similar voices/accents;
- there was a third speaker not detected;
- he will send more detail later.

## Intake rules

1. Extract the document to markdown/text and save the raw extraction under the active project `INBOX/`.
2. Preserve the original file path and extraction date in frontmatter.
3. Write the user's caveat into the raw intake or synthesis artifact before analyzing.
4. Treat speaker labels as weak evidence. Attribute by context and confidence, not label alone.
5. When uncertain, say “likely user,” “likely collaborator,” or “Speaker 1 later may merge collaborator/collaborator.”
6. Do not turn raw transcripts into public artifacts. They may contain private third-party, substance-use, medical, legal, or family details.
7. Produce a synthesis artifact separate from the raw extraction.
8. For business/life-direction transcripts, synthesize into:
   - current truth;
   - speaker-label caveat;
   - signal vs noise;
   - people/roles map;
   - 7–30 day proof loop;
   - money/scope boundaries;
   - risks/stop conditions;
   - one next 24h action.

## Speaker-label handling

Use a confidence ladder:

- **High confidence**: self-identifying details match the person.
- **Medium confidence**: topic/context strongly suggests the person.
- **Low confidence**: app label only.

Never base sensitive claims solely on an app label.

## Privacy and public-use boundary

Raw transcripts often include:

- health details;
- substance-use details;
- family/friend stories;
- private business/legal details;
- names of third parties;
- medical or medication discussion.

Default: private analysis only. Public content requires separate filtering, consent, anonymization, and approval.
