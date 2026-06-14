# Telegram remote-device artifact delivery — 2026-05-26

## Trigger

user is chatting with coordinator on Telegram while using a different device from the local machine, and asks to "send it here", "send it over Telegram", "so I can save/download it", or "full text here".

## Failure pattern observed

coordinator created a useful local Markdown packet on the local machine and repeatedly replied with a Mac filesystem path or `MEDIA:` reference in the assistant response. user was on a secondary machine and needed the actual content delivered through Telegram. The path was not usable to him from the secondary machine, causing frustration.

## Correct pattern

1. Infer the user needs a Telegram-available artifact, not a local machine path.
2. If a file attachment is requested:
   - copy or write the artifact under Hermes media cache, e.g. `/path/to/your/workspace>.md`;
   - send it with `send_message(target="telegram", message="...\n\nMEDIA:/path/to/your/workspace>.md")`;
   - include a `.txt` fallback only if useful.
3. If user says copy/paste or the attachment path is still not working, stop attempting file delivery and paste the full text directly in the Telegram chat.
4. Do not repeat a local Desktop path as the solution unless user explicitly says he is on the local machine or needs the local path for later.

## Verification

- Confirm the source file exists before sending.
- For external/client-facing text, scan for forbidden business terms, secrets, contact info, and anything user asked to remove before delivery.
- Prefer concise apology + immediate corrected action after a delivery failure. Do not explain the mechanism at length.

## User-facing language

Good:

> You're right. You're on the secondary machine, so the local machine path is useless. I am sending the actual attachment through Telegram now.

If attachment keeps failing:

> Forget the attachment. Here is the full text to copy.

Bad:

> MEDIA:/path/to/your/workspace

when the user is asking to download/save it on another device and the media upload has not actually been sent through Telegram.
