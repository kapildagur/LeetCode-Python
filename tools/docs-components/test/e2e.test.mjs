// Browser tests for lc-trace. They serve the repository, open a fixture page
// in Chromium and drive the components through their controls.
//
// Set LC_CHROME to the path of a Chromium or Chrome binary when the default
// /usr/bin/google-chrome is not installed.

import { after, before, describe, test } from 'node:test';
import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { extname, join, normalize } from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright-core';

const ROOT = fileURLToPath(new URL('../../../', import.meta.url));
const CONTENT_TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.svg': 'image/svg+xml',
};

function startServer() {
  return new Promise((resolve) => {
    const server = createServer(async (request, response) => {
      const { pathname } = new URL(request.url, 'http://localhost');
      const path = normalize(join(ROOT, decodeURIComponent(pathname)));
      if (!path.startsWith(ROOT)) {
        response.writeHead(403).end();
        return;
      }
      try {
        const body = await readFile(path);
        response.writeHead(200, { 'content-type': CONTENT_TYPES[extname(path)] ?? 'application/octet-stream' });
        response.end(body);
      } catch {
        response.writeHead(404, { 'content-type': 'text/plain' }).end('not found');
      }
    });
    server.listen(0, '127.0.0.1', () => resolve(server));
  });
}

describe('lc-trace in Chromium', () => {
  let server;
  let browser;
  let page;

  before(async () => {
    server = await startServer();
    const base = `http://127.0.0.1:${server.address().port}`;
    browser = await chromium.launch({
      executablePath: process.env.LC_CHROME ?? '/usr/bin/google-chrome',
      args: ['--no-sandbox'],
    });
    page = await browser.newPage();
    page.on('pageerror', (error) => {
      throw error;
    });
    await page.goto(`${base}/tools/docs-components/test/fixture.html`);
    await page.waitForFunction(() => document.getElementById('brute').shadowRoot?.querySelector('.counter')?.textContent === 'Step 1 of 3');
  });

  after(async () => {
    await browser?.close();
    server?.close();
  });

  // Reads the text of an element inside a component's shadow root.
  async function text(id, selector) {
    return page.evaluate(
      ([componentId, query]) => document.getElementById(componentId).shadowRoot.querySelector(query)?.textContent ?? null,
      [id, selector],
    );
  }

  async function waitForText(id, selector, expected) {
    await page.waitForFunction(
      ([componentId, query, value]) => document.getElementById(componentId).shadowRoot.querySelector(query)?.textContent === value,
      [id, selector, expected],
    );
  }

  // Controls are found by their data-action attribute. Their text changes
  // (Play becomes Pause), so a text match would lose the button mid-test.
  function button(id, action) {
    return page.locator(`#${id} >> [data-action="${action}"]`);
  }

  test('loads a trace from src and shows the first step', async () => {
    assert.equal(await text('brute', '.counter'), 'Step 1 of 3');
    assert.match(await text('brute', '.caption'), /^Check 1: i = 0, j = 1/);
    assert.equal(await text('brute', '.title'), 'Two Sum, brute force checks for nums = [3, 2, 4], target = 6');
  });

  test('Next and Prev move one step and disable at the ends', async () => {
    await button('brute', 'prev').focus();
    assert.equal(await button('brute', 'prev').isDisabled(), true);

    await button('brute', 'next').click();
    await waitForText('brute', '.counter', 'Step 2 of 3');
    assert.match(await text('brute', '.caption'), /^Check 2/);

    await button('brute', 'next').click();
    await waitForText('brute', '.counter', 'Step 3 of 3');
    assert.equal(await button('brute', 'next').isDisabled(), true);

    await button('brute', 'prev').click();
    await waitForText('brute', '.counter', 'Step 2 of 3');
  });

  test('the map panel appears only for steps that have one', async () => {
    const mapHidden = () => page.evaluate(() => document.getElementById('brute').shadowRoot.querySelector('lc-map').classList.contains('hidden'));
    assert.equal(await mapHidden(), true);

    const hashMapHeader = await page.evaluate(() => {
      const map = document.getElementById('opt').shadowRoot.querySelector('lc-map');
      return map.classList.contains('hidden') ? null : map.shadowRoot.querySelector('h2').textContent;
    });
    assert.equal(hashMapHeader, 'seen after step');
  });

  test('arrow keys move a focused component, and Home and End jump', async () => {
    await page.focus('#opt');
    await page.keyboard.press('ArrowRight');
    await waitForText('opt', '.counter', 'Step 2 of 3');
    await page.keyboard.press('End');
    await waitForText('opt', '.counter', 'Step 3 of 3');
    await page.keyboard.press('Home');
    await waitForText('opt', '.counter', 'Step 1 of 3');
    await page.keyboard.press('ArrowLeft');
    await waitForText('opt', '.counter', 'Step 1 of 3');
  });

  test('Play advances to the last step and stops there', async () => {
    const play = await button('brute', 'play');
    await page.focus('#brute');
    await page.keyboard.press('Home');
    await waitForText('brute', '.counter', 'Step 1 of 3');
    await play.click();
    assert.equal(await play.getAttribute('aria-pressed'), 'true');
    await waitForText('brute', '.counter', 'Step 3 of 3');
    await page.waitForFunction(() => document.getElementById('brute').shadowRoot.querySelector('[data-action="play"]').textContent === 'Play');
    assert.equal(await play.getAttribute('aria-pressed'), 'false');
  });

  test('a missing file shows an error that names the URL and the status', async () => {
    await page.waitForFunction(() => document.getElementById('missing').shadowRoot.querySelector('.error')?.textContent?.length > 0);
    assert.equal(
      await text('missing', '.error'),
      'Could not load the trace from /no-such-trace.json: HTTP 404',
    );
  });

  test('an invalid trace shows the path of the bad field and the bad value', async () => {
    await page.waitForFunction(() => document.getElementById('bad').shadowRoot.querySelector('.error')?.textContent?.length > 0);
    assert.equal(
      await text('bad', '.error'),
      'trace.steps[0].cells[0].role: expected one of plain, i, j, match, stored; got "red"',
    );
  });

  test('a trace given inline in a script element renders', async () => {
    await waitForText('inline', '.caption', 'Only step');
    assert.equal(await text('inline', '.counter'), 'Step 1 of 1');
  });

  test('the theme attribute changes the colour variables of a component', async () => {
    const background = (id) => page.evaluate((componentId) => getComputedStyle(document.getElementById(componentId)).getPropertyValue('--lc-bg').trim(), id);
    assert.equal(await background('brute'), '#ffffff');
    assert.equal(await background('opt'), '#202124');
  });
});
