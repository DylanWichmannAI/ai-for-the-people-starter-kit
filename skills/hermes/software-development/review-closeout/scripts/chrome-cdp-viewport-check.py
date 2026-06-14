#!/usr/bin/env python3
"""Chrome CDP viewport overflow checker.

Usage:
  1. Start a local static server for the site under test.
  2. Start Chrome with remote debugging, e.g.:
     /Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome \
       --headless=new --remote-debugging-port=9230 \
       --user-data-dir=/tmp/coordinator-cdp-viewport \
       --disable-gpu --no-first-run --no-default-browser-check about:blank
  3. Run:
     python3 chrome_cdp_viewport_check.py \
       --cdp-port 9230 \
       --base-url http://127.0.0.1:8026 \
       --pages index.html,dw-ai-consultancy.html,terms.html \
       --widths 390,430,1280

Requires: Python 3.9+ and `websockets` package available in the Hermes environment.
"""
from __future__ import annotations

import argparse
import asyncio
import json
import sys
import urllib.parse
import urllib.request
from typing import Any, Dict, List

import websockets


def http_json(port: int, path: str, method: str = "GET") -> Dict[str, Any]:
    req = urllib.request.Request(f"http://127.0.0.1:{port}{path}", method=method)
    with urllib.request.urlopen(req, timeout=5) as response:
        return json.loads(response.read().decode())


async def probe(port: int, base_url: str, page: str, width: int) -> Dict[str, Any]:
    target = http_json(port, "/json/new?" + urllib.parse.quote("about:blank", safe=""), method="PUT")
    try:
        async with websockets.connect(target["webSocketDebuggerUrl"], open_timeout=5, close_timeout=1) as ws:
            seq = 0
            pending: Dict[int, asyncio.Future] = {}

            async def reader() -> None:
                async for raw in ws:
                    msg = json.loads(raw)
                    if "id" in msg and msg["id"] in pending:
                        pending.pop(msg["id"]).set_result(msg)

            reader_task = asyncio.create_task(reader())

            async def send(method: str, params: Dict[str, Any] | None = None) -> Dict[str, Any]:
                nonlocal seq
                seq += 1
                fut = asyncio.get_event_loop().create_future()
                pending[seq] = fut
                await ws.send(json.dumps({"id": seq, "method": method, "params": params or {}}))
                msg = await asyncio.wait_for(fut, timeout=5)
                if "error" in msg:
                    raise RuntimeError(msg["error"])
                return msg

            await send("Page.enable")
            await send("Runtime.enable")
            await send(
                "Emulation.setDeviceMetricsOverride",
                {
                    "width": width,
                    "height": 1400 if width < 600 else 1200,
                    "deviceScaleFactor": 2 if width < 600 else 1,
                    "mobile": width < 600,
                },
            )
            url = base_url.rstrip("/") + "/" + page.lstrip("/")
            await send("Page.navigate", {"url": url})
            for _ in range(40):
                result = await send("Runtime.evaluate", {"expression": "document.readyState", "returnByValue": True})
                if result["result"]["result"].get("value") == "complete":
                    break
                await asyncio.sleep(0.1)

            expr = """
(() => {
  const offenders = [...document.querySelectorAll('body *')]
    .map(el => ({tag: el.tagName, id: el.id, cls: el.className, rect: el.getBoundingClientRect()}))
    .filter(x => x.rect && (x.rect.right > innerWidth + 1 || x.rect.left < -1))
    .slice(0, 20)
    .map(x => ({tag: x.tag, id: x.id, cls: String(x.cls).slice(0, 120), left: Math.round(x.rect.left), right: Math.round(x.rect.right)}));
  return {
    title: document.title,
    innerWidth,
    scrollWidth: document.documentElement.scrollWidth,
    bodyScrollWidth: document.body.scrollWidth,
    offenders
  };
})()
"""
            result = await send("Runtime.evaluate", {"expression": expr, "returnByValue": True})
            reader_task.cancel()
            value = result["result"]["result"]["value"]
            return {"page": page, "requestedWidth": width, **value}
    finally:
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{port}/json/close/{target['id']}", timeout=3).read()
        except Exception:
            pass


async def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cdp-port", type=int, default=9230)
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--pages", required=True, help="Comma-separated page paths")
    parser.add_argument("--widths", default="390,430,1280", help="Comma-separated viewport widths")
    args = parser.parse_args()

    pages = [p.strip() for p in args.pages.split(",") if p.strip()]
    widths = [int(w.strip()) for w in args.widths.split(",") if w.strip()]

    results: List[Dict[str, Any]] = []
    for width in widths:
        for page in pages:
            results.append(await probe(args.cdp_port, args.base_url, page, width))

    print(json.dumps(results, indent=2))
    failures = [
        r
        for r in results
        if r["innerWidth"] != r["requestedWidth"]
        or r["scrollWidth"] > r["innerWidth"] + 1
        or r["bodyScrollWidth"] > r["innerWidth"] + 1
    ]
    if failures:
        print("FAIL: viewport overflow detected", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
