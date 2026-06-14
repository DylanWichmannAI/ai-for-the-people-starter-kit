#!/usr/bin/env node
/*
Premium landing page audit for user/coordinator review gates.

Requires Chrome/Chromium with remote debugging on http://127.0.0.1:9222.
Usage:
  node scripts/premium_landing_page_audit.mjs \
    http://127.0.0.1:8000/agent-blueprint.html \
    http://127.0.0.1:8000/agent-blueprint-story.html

Checks:
- mobile + desktop viewport widths
- document horizontal overflow
- right-edge offenders
- console messages/errors
- reveal-on-scroll completion after real scroll pass
- final CTA/footer presence at page end
*/

const CDP = process.env.CDP_BASE || 'http://127.0.0.1:9222';
const urls = process.argv.slice(2);
const widths = [320, 375, 390, 430, 1024, 1280, 1366, 1440];

if (!urls.length) {
  console.error('usage: node scripts/premium_landing_page_audit.mjs <url> [url...]');
  process.exit(2);
}

function withTimeout(promise, ms, label) {
  return Promise.race([
    promise,
    new Promise((_, reject) => setTimeout(() => reject(new Error(`timeout: ${label}`)), ms)),
  ]);
}

async function audit(url, width) {
  const mobile = width <= 430;
  const tab = await withTimeout(fetch(`${CDP}/json/new?about:blank`, { method: 'PUT' }).then(r => r.json()), 5000, 'new-tab');
  const ws = new WebSocket(tab.webSocketDebuggerUrl);
  let id = 0;
  const pending = new Map();
  const consoleMessages = [];
  const errors = [];

  ws.addEventListener('message', event => {
    const msg = JSON.parse(event.data);
    if (msg.id != null && pending.has(msg.id)) {
      const { resolve, reject } = pending.get(msg.id);
      pending.delete(msg.id);
      if (msg.error) reject(new Error(JSON.stringify(msg.error)));
      else resolve(msg.result);
      return;
    }
    if (msg.method === 'Runtime.consoleAPICalled') consoleMessages.push(msg.params.type);
    if (msg.method === 'Runtime.exceptionThrown') errors.push(msg.params.exceptionDetails?.text || 'exception');
  });

  await withTimeout(new Promise(resolve => ws.addEventListener('open', resolve)), 5000, 'ws-open');
  const send = (method, params = {}) => withTimeout(new Promise((resolve, reject) => {
    const mid = ++id;
    pending.set(mid, { resolve, reject });
    ws.send(JSON.stringify({ id: mid, method, params }));
  }), 10000, method);

  await send('Page.enable');
  await send('Runtime.enable');
  await send('Console.enable');
  await send('Emulation.setDeviceMetricsOverride', {
    width,
    height: mobile ? 1600 : 1200,
    deviceScaleFactor: mobile ? 2 : 1,
    mobile,
    screenWidth: width,
    screenHeight: mobile ? 1600 : 1200,
  });
  if (mobile) {
    await send('Emulation.setUserAgentOverride', {
      userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1',
    });
  }

  const loadP = new Promise(resolve => {
    const handler = event => {
      const msg = JSON.parse(event.data);
      if (msg.method === 'Page.loadEventFired') {
        ws.removeEventListener('message', handler);
        resolve();
      }
    };
    ws.addEventListener('message', handler);
  });
  await send('Page.navigate', { url });
  await withTimeout(loadP, 12000, 'load');
  await new Promise(resolve => setTimeout(resolve, 700));

  // Scroll through the page to trigger IntersectionObserver reveals, then measure at bottom.
  await send('Runtime.evaluate', {
    awaitPromise: true,
    expression: `(async () => {
      const total = document.documentElement.scrollHeight;
      const step = Math.max(240, window.innerHeight * 0.55);
      for (let y = 0; y <= total + window.innerHeight; y += step) {
        window.scrollTo(0, y);
        await new Promise(r => setTimeout(r, 80));
      }
      window.scrollTo(0, document.documentElement.scrollHeight);
      await new Promise(r => setTimeout(r, 450));
    })()`,
  });

  const result = await send('Runtime.evaluate', {
    returnByValue: true,
    expression: `JSON.stringify((() => {
      const cw = document.documentElement.clientWidth;
      const sw = document.documentElement.scrollWidth;
      const offenders = Array.from(document.querySelectorAll('body *')).map(el => {
        const r = el.getBoundingClientRect();
        return {
          tag: el.tagName,
          cls: String(el.className).slice(0, 80),
          text: (el.innerText || '').replace(/\\s+/g, ' ').slice(0, 80),
          left: Math.round(r.left),
          right: Math.round(r.right),
          over: Math.round(r.right - cw),
        };
      }).filter(x => x.over > 1).sort((a, b) => b.over - a.over).slice(0, 8);
      const reveals = Array.from(document.querySelectorAll('.reveal'));
      const final = document.querySelector('.final-cta');
      const footer = document.querySelector('.footer, footer');
      const navBuy = document.querySelector('.nav-buy');
      const navStyle = navBuy ? getComputedStyle(navBuy) : null;
      return {
        url: location.href,
        width: ${width},
        mobile: ${mobile},
        sw,
        cw,
        overflow: sw !== cw,
        offenders,
        revealVisible: reveals.filter(el => el.classList.contains('is-visible')).length,
        revealTotal: reveals.length,
        finalExists: !!final,
        footerExists: !!footer,
        finalText: final?.innerText.replace(/\\s+/g, ' ').slice(0, 140),
        footerText: footer?.innerText.replace(/\\s+/g, ' ').slice(0, 100),
        h1: document.querySelector('h1')?.innerText.replace(/\\s+/g, ' '),
        navBuy: navBuy ? { text: navBuy.innerText, bg: navStyle.backgroundColor, color: navStyle.color, href: navBuy.href } : null,
      };
    })())`,
  });

  const data = JSON.parse(result.result.value);
  data.consoleMessages = consoleMessages.length;
  data.errors = errors.length;
  ws.close();
  try { await fetch(`${CDP}/json/close/${tab.id}`); } catch {}
  return data;
}

let failed = false;
for (const url of urls) {
  for (const width of widths) {
    try {
      const r = await audit(url, width);
      const ok = !r.overflow && r.errors === 0 && r.finalExists && r.footerExists && (r.revealTotal === 0 || r.revealVisible === r.revealTotal);
      if (!ok) failed = true;
      console.log(`${ok ? 'OK' : 'FAIL'} ${width}px ${url} sw=${r.sw} cw=${r.cw} reveals=${r.revealVisible}/${r.revealTotal} console=${r.consoleMessages} errors=${r.errors}`);
      if (!ok) console.log(JSON.stringify(r, null, 2));
    } catch (err) {
      failed = true;
      console.log(`FAIL ${width}px ${url} ${err.message}`);
    }
  }
}
process.exit(failed ? 1 : 0);
