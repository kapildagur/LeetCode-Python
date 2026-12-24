// Custom elements for stepping through an algorithm on an array.
//
// lc-array  draws the cells and their pointers.
// lc-map    draws a key to value table, such as a hash map.
// lc-trace  loads a trace, then adds the controls, caption and legend.
//
// Each element uses a shadow root, so page styles do not reach it. Colours come
// from CSS custom properties, which a page can change through the theme attribute.

import {
  DEFAULT_LABEL,
  clampStep,
  legendFor,
  stepText,
  validateTrace,
} from './trace-model.js';

const DEFAULT_INTERVAL_MS = 1600;
const MIN_INTERVAL_MS = 300;
const MAX_INTERVAL_MS = 10000;

const STYLE = `
  :host {
    display: block;
    --lc-bg: #ffffff;
    --lc-fg: #202124;
    --lc-muted: #5f6368;
    --lc-panel: #f8f9fa;
    --lc-line: #dadce0;
    --lc-board: #e8eaed;
    --lc-cell: #ffffff;
    --lc-cell-fg: #202124;
    --lc-edge: #5f6368;
    --lc-accent: #1a73e8;
    --lc-frame: transparent;
    --lc-frame-shadow: none;
    --lc-btn: #ffffff;
    --lc-btn-fg: #202124;
    --lc-ptr-i: #a8430f;
    --lc-ptr-j: #1f63b4;
    --lc-ptr-match: #137a52;
    --lc-role-i: #eb6834;
    --lc-role-j: #2a78d6;
    --lc-role-match: #1baf7a;
    --lc-role-stored: #6250d6;
    --lc-role-stored-ink: #ffffff;
    --lc-role-ink: #0b0b0b;
    color: var(--lc-fg);
    font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
    font-size: 15px;
    line-height: 1.45;
  }
  :host([theme="dark"]) {
    --lc-bg: #202124;
    --lc-fg: #e8eaed;
    --lc-muted: #9aa0a6;
    --lc-panel: #2b2d31;
    --lc-line: #5f6368;
    --lc-board: #303134;
    --lc-cell: #3c4043;
    --lc-cell-fg: #e8eaed;
    --lc-edge: #9aa0a6;
    --lc-accent: #8ab4f8;
    --lc-btn: #3c4043;
    --lc-btn-fg: #e8eaed;
    --lc-ptr-i: #ff9b6b;
    --lc-ptr-j: #7eb6ff;
    --lc-ptr-match: #6ee7b7;
    --lc-role-i: #d95926;
    --lc-role-j: #3987e5;
    --lc-role-match: #199e70;
    --lc-role-stored: #9085e9;
    --lc-role-stored-ink: #0b0b0b;
    --lc-role-ink: #0b0b0b;
  }
  :host([theme="board"]) {
    --lc-bg: #14532d;
    --lc-fg: #f0fdf4;
    --lc-muted: #bbf7d0;
    --lc-panel: #166534;
    --lc-line: #15803d;
    --lc-board: #1f6f43;
    --lc-cell: #fdf6e3;
    --lc-cell-fg: #3b2f1e;
    --lc-edge: #6b4423;
    --lc-accent: #fde68a;
    --lc-frame: #8b5a2b;
    --lc-frame-shadow: inset 0 0 0 6px #8b5a2b, 0 6px 18px rgba(0, 0, 0, 0.35);
    --lc-btn: #fdf6e3;
    --lc-btn-fg: #3b2f1e;
    --lc-ptr-i: #fde68a;
    --lc-ptr-j: #e0ecff;
    --lc-ptr-match: #bbf7d0;
    --lc-role-i: #eb6834;
    --lc-role-j: #2a78d6;
    --lc-role-match: #1baf7a;
    --lc-role-stored: #6250d6;
    --lc-role-stored-ink: #ffffff;
    --lc-role-ink: #0b0b0b;
  }
  @media (prefers-color-scheme: dark) {
    :host(:not([theme])) , :host([theme="auto"]) {
      --lc-bg: #202124;
      --lc-fg: #e8eaed;
      --lc-muted: #9aa0a6;
      --lc-panel: #2b2d31;
      --lc-line: #5f6368;
      --lc-board: #303134;
      --lc-cell: #3c4043;
      --lc-cell-fg: #e8eaed;
      --lc-edge: #9aa0a6;
      --lc-accent: #8ab4f8;
      --lc-btn: #3c4043;
      --lc-btn-fg: #e8eaed;
      --lc-ptr-i: #ff9b6b;
      --lc-ptr-j: #7eb6ff;
      --lc-ptr-match: #6ee7b7;
    --lc-role-i: #d95926;
    --lc-role-j: #3987e5;
    --lc-role-match: #199e70;
    --lc-role-stored: #9085e9;
    --lc-role-stored-ink: #0b0b0b;
    --lc-role-ink: #0b0b0b;
    }
  }

  .panel {
    background: var(--lc-panel);
    border: 1px solid var(--lc-line);
    border-radius: 10px;
    padding: 16px;
  }
  .title { margin: 0 0 8px; font-weight: 700; font-size: 16px; }
  .stage { display: flex; flex-wrap: wrap; gap: 24px; align-items: flex-start; }

  /* Array board */
  .board {
    display: inline-flex;
    flex-direction: column;
    gap: 2px;
    padding: 16px 14px;
    border-radius: 8px;
    background: var(--lc-board);
    border: 6px solid var(--lc-frame);
    box-shadow: var(--lc-frame-shadow);
  }
  .row { display: flex; }
  .ptr {
    width: 60px;
    height: 38px;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    align-items: center;
    font-size: 14px;
    font-weight: 700;
    line-height: 1;
    color: var(--lc-fg);
  }
  .ptr:not(:empty)::after { content: "\\25BC"; font-size: 12px; margin-top: 3px; }
  .cell {
    width: 60px;
    height: 54px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 22px;
    font-weight: 700;
    border: 1px solid var(--lc-edge);
    background: var(--lc-cell);
    color: var(--lc-cell-fg);
    transition: transform 0.15s ease, background-color 0.2s ease;
  }
  .cell:hover { transform: translateY(-2px); }
  .idx { width: 60px; text-align: center; font-size: 12px; color: var(--lc-muted); }

  /* Roles. One colour per meaning, the same in every theme. The fill goes on
     cells and map rows only; pointers take the colour as text. */
  .cell.r-i, .entry.r-i { background: var(--lc-role-i); color: var(--lc-role-ink); }
  .cell.r-j { background: var(--lc-role-j); color: var(--lc-role-ink); }
  .cell.r-match, .entry.r-match { background: var(--lc-role-match); color: var(--lc-role-ink); }
  .cell.r-stored, .entry.r-stored { background: var(--lc-role-stored); color: var(--lc-role-stored-ink); }
  .ptr.r-i { color: var(--lc-ptr-i); }
  .ptr.r-j { color: var(--lc-ptr-j); }
  .ptr.r-match { color: var(--lc-ptr-match); }

  /* Hash map table */
  .map {
    min-width: 170px;
    border: 1px solid var(--lc-edge);
    border-radius: 6px;
    overflow: hidden;
    background: var(--lc-cell);
    color: var(--lc-cell-fg);
  }
  .map h2 { margin: 0; padding: 8px 10px; font-size: 14px; background: var(--lc-board); color: var(--lc-fg); }
  .entry { display: grid; grid-template-columns: 1fr 1fr; border-top: 1px solid var(--lc-edge); }
  .entry span { padding: 8px 10px; text-align: center; font-size: 16px; }
  .empty { padding: 10px; color: var(--lc-muted); font-size: 14px; }

  /* Controls */
  .controls { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin-top: 14px; }
  button {
    font: inherit;
    font-size: 14px;
    padding: 6px 12px;
    border: 1px solid var(--lc-line);
    border-radius: 6px;
    background: var(--lc-btn);
    color: var(--lc-btn-fg);
    cursor: pointer;
  }
  button:hover:not(:disabled) { border-color: var(--lc-accent); }
  button:disabled { opacity: 0.45; cursor: default; }
  button[aria-pressed="true"] { outline: 2px solid var(--lc-accent); outline-offset: 1px; }
  button:focus-visible, input:focus-visible { outline: 2px solid var(--lc-accent); outline-offset: 2px; }
  input[type="range"] { flex: 1 1 160px; min-width: 120px; max-width: 260px; accent-color: var(--lc-accent); }
  .counter { min-width: 96px; text-align: center; font-size: 14px; color: var(--lc-muted); font-variant-numeric: tabular-nums; }

  .caption { margin: 14px 0 4px; font-size: 15px; }
  .note { margin: 0; font-size: 14px; color: var(--lc-muted); }
  .legend { display: flex; flex-wrap: wrap; gap: 14px; margin-top: 12px; font-size: 13px; color: var(--lc-muted); }
  .legend span { display: inline-flex; align-items: center; gap: 6px; }
  .chip { width: 14px; height: 14px; border-radius: 3px; border: 1px solid var(--lc-edge); display: inline-block; }
  .chip.r-i { background: var(--lc-role-i); }
  .chip.r-j { background: var(--lc-role-j); }
  .chip.r-match { background: var(--lc-role-match); }
  .chip.r-stored { background: var(--lc-role-stored); }
  .error { color: #b3261e; font-weight: 600; }
  :host([theme="dark"]) .error, :host([theme="board"]) .error { color: #fca5a5; }
  .hidden { display: none; }

  @media (max-width: 560px) {
    .cell, .idx, .ptr { width: 50px; }
    .cell { height: 46px; font-size: 18px; }
  }
  @media (prefers-reduced-motion: reduce) {
    .cell { transition: none; }
  }
`;

const ROLE_TEXT = {
  plain: 'unused',
  ...DEFAULT_LABEL,
};

function element(tag, attributes = {}, children = []) {
  const node = document.createElement(tag);
  for (const [name, value] of Object.entries(attributes)) {
    if (value !== undefined && value !== null) node.setAttribute(name, String(value));
  }
  const list = Array.isArray(children) ? children : [children];
  for (const child of list) {
    if (child === null || child === undefined) continue;
    node.append(child instanceof Node ? child : document.createTextNode(String(child)));
  }
  return node;
}

function styleElement() {
  return element('style', {}, STYLE);
}

function arrayBoard(cells) {
  const pointers = element('div', { class: 'row', 'aria-hidden': 'true' });
  const values = element('div', { class: 'row' });
  const indexes = element('div', { class: 'row', 'aria-hidden': 'true' });
  cells.forEach((cell, k) => {
    const role = cell.role ?? 'plain';
    pointers.append(
      element('div', { class: `ptr r-${role}` }, cell.pointer ? cell.pointer : ''),
    );
    const description = `index ${k}, value ${cell.value}, ${ROLE_TEXT[role]}`;
    values.append(
      element(
        'div',
        { class: role === 'plain' ? 'cell' : `cell r-${role}`, title: description, role: 'img', 'aria-label': description },
        String(cell.value),
      ),
    );
    indexes.append(element('div', { class: 'idx' }, String(k)));
  });
  return element('div', { class: 'board', role: 'group', 'aria-label': 'Array cells' }, [
    pointers,
    values,
    indexes,
  ]);
}

function mapTable(header, entries) {
  const rows = entries.length === 0
    ? [element('div', { class: 'empty' }, 'empty')]
    : entries.map((entry) => {
      const role = entry.role ?? 'plain';
      const cls = role === 'plain' ? 'entry' : `entry r-${role}`;
      return element('div', { class: cls, title: `key ${entry.key}, index ${entry.value}` }, [
        element('span', {}, String(entry.key)),
        element('span', {}, String(entry.value)),
      ]);
    });
  return element('div', { class: 'map', role: 'group', 'aria-label': header }, [
    element('h2', {}, header),
    ...rows,
  ]);
}

/** Draws an array as a row of cells with optional pointers. Set `cells` to update it. */
class LcArray extends HTMLElement {
  #cells = [];

  set cells(value) {
    this.#cells = Array.isArray(value) ? value : [];
    this.#render();
  }

  get cells() {
    return this.#cells;
  }

  connectedCallback() {
    this.#render();
  }

  #render() {
    if (!this.shadowRoot) this.attachShadow({ mode: 'open' });
    this.shadowRoot.replaceChildren(styleElement(), arrayBoard(this.#cells));
  }
}

/** Draws a key to value table. Set `header` and `entries` to update it. */
class LcMap extends HTMLElement {
  #header = '';
  #entries = [];

  set header(value) {
    this.#header = String(value ?? '');
    this.#render();
  }

  set entries(value) {
    this.#entries = Array.isArray(value) ? value : [];
    this.#render();
  }

  connectedCallback() {
    this.#render();
  }

  #render() {
    if (!this.shadowRoot) this.attachShadow({ mode: 'open' });
    this.shadowRoot.replaceChildren(styleElement(), mapTable(this.#header, this.#entries));
  }
}

/**
 * Steps through a trace.
 *
 * Attributes: src (URL of a trace JSON file), step (start index, from 0),
 * interval (milliseconds between steps when playing), theme (light, dark,
 * board or auto). Without src, the trace is read from a child
 * <script type="application/json"> element.
 */
class LcTrace extends HTMLElement {
  #trace = null;
  #index = 0;
  #timer = null;
  #loadToken = 0;
  #parts = null;

  static get observedAttributes() {
    return ['src'];
  }

  constructor() {
    super();
    this.attachShadow({ mode: 'open' });
  }

  connectedCallback() {
    if (!this.hasAttribute('tabindex')) this.tabIndex = 0;
    if (!this.hasAttribute('role')) this.setAttribute('role', 'region');
    this.addEventListener('keydown', this.#onKey);
    this.#build();
    this.#load();
  }

  disconnectedCallback() {
    this.removeEventListener('keydown', this.#onKey);
    this.#stop();
  }

  attributeChangedCallback(name, previous, current) {
    if (name === 'src' && previous !== current && this.isConnected) this.#load();
  }

  /** Shows a trace object that was built in code. */
  set trace(value) {
    this.#setTrace(value);
  }

  get trace() {
    return this.#trace;
  }

  /** The index of the step on screen, from 0. */
  get index() {
    return this.#index;
  }

  /** Moves to a step. Out of range values stop at the nearest end. */
  goTo(index) {
    if (!this.#trace) return;
    this.#index = clampStep(index, this.#trace.steps.length);
    this.#render();
  }

  #build() {
    if (this.#parts) return;
    const shadow = this.shadowRoot;
    const title = element('p', { class: 'title' });
    const board = element('lc-array');
    const map = element('lc-map', { class: 'hidden' });
    const caption = element('p', { class: 'caption', 'aria-live': 'polite' });
    const note = element('p', { class: 'note' });
    const prev = element('button', { type: 'button', 'data-action': 'prev', 'aria-label': 'Previous step' }, '← Prev');
    const play = element('button', { type: 'button', 'data-action': 'play', 'aria-pressed': 'false' }, 'Play');
    const next = element('button', { type: 'button', 'data-action': 'next', 'aria-label': 'Next step' }, 'Next →');
    const counter = element('span', { class: 'counter', 'aria-live': 'polite' });
    const slider = element('input', { type: 'range', min: '0', max: '0', value: '0', 'aria-label': 'Step' });
    const legend = element('div', { class: 'legend' });
    const status = element('p', { class: 'error hidden', role: 'alert' });

    prev.addEventListener('click', () => this.#move(-1));
    next.addEventListener('click', () => this.#move(1));
    play.addEventListener('click', () => this.#toggle());
    slider.addEventListener('input', (event) => {
      this.#stop();
      this.goTo(Number(event.target.value));
    });

    const controls = element('div', { class: 'controls' }, [prev, play, next, counter, slider]);
    const stage = element('div', { class: 'stage' }, [board, map]);
    const panel = element('div', { class: 'panel' }, [title, stage, caption, note, controls, legend, status]);
    shadow.replaceChildren(styleElement(), panel);
    this.#parts = { title, board, map, caption, note, prev, play, next, counter, slider, legend, status };
  }

  #showError(message) {
    this.#trace = null;
    this.#stop();
    this.#parts.status.textContent = message;
    this.#parts.status.classList.remove('hidden');
    this.#parts.title.textContent = '';
    this.#parts.board.cells = [];
    this.#parts.map.classList.add('hidden');
    this.#parts.caption.textContent = '';
    this.#parts.note.textContent = '';
    this.#parts.legend.replaceChildren();
    this.#parts.counter.textContent = '';
    this.#setControlsEnabled(false);
  }

  #setControlsEnabled(enabled) {
    const { prev, play, next, slider } = this.#parts;
    prev.disabled = !enabled;
    play.disabled = !enabled;
    next.disabled = !enabled;
    slider.disabled = !enabled;
  }

  async #load() {
    const token = ++this.#loadToken;
    const src = this.getAttribute('src');
    let data;
    try {
      if (src) {
        const response = await fetch(src);
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        data = await response.json();
      } else {
        const script = this.querySelector('script[type="application/json"]');
        if (!script) throw new Error('no src attribute and no JSON script child');
        data = JSON.parse(script.textContent);
      }
    } catch (error) {
      if (token !== this.#loadToken) return;
      this.#showError(`Could not load the trace${src ? ` from ${src}` : ''}: ${error.message}`);
      return;
    }
    if (token !== this.#loadToken) return;
    this.#setTrace(data);
  }

  #setTrace(data) {
    try {
      this.#trace = validateTrace(data);
    } catch (error) {
      this.#showError(error.message);
      return;
    }
    this.#parts.status.classList.add('hidden');
    this.#setControlsEnabled(true);
    this.#index = clampStep(Number(this.getAttribute('step') ?? 0), this.#trace.steps.length);
    this.#render();
  }

  #render() {
    const { trace } = this;
    if (!trace) return;
    const count = trace.steps.length;
    const step = trace.steps[this.#index];
    const { title, board, map, caption, note, prev, next, counter, slider, legend } = this.#parts;

    title.textContent = trace.title;
    this.setAttribute('aria-label', trace.title);
    board.cells = step.cells;
    if (step.map) {
      map.classList.remove('hidden');
      map.header = step.map.header;
      map.entries = step.map.entries;
    } else {
      map.classList.add('hidden');
    }
    caption.textContent = step.caption;
    note.textContent = step.note ?? '';
    counter.textContent = stepText(this.#index, count);
    slider.max = String(count - 1);
    slider.value = String(this.#index);
    prev.disabled = this.#index === 0;
    next.disabled = this.#index === count - 1;
    legend.replaceChildren(
      ...legendFor(trace).map((item) => {
        const chip = element('span', { class: `chip r-${item.role}`, 'aria-hidden': 'true' });
        return element('span', {}, [chip, item.label]);
      }),
    );
  }

  #move(delta) {
    this.#stop();
    this.goTo(this.#index + delta);
  }

  #jump(index) {
    if (!this.#trace) return;
    this.#stop();
    this.goTo(index);
  }

  #toggle() {
    if (this.#timer) {
      this.#stop();
    } else {
      this.#start();
    }
  }

  #start() {
    if (!this.#trace) return;
    const requested = Number(this.getAttribute('interval') ?? DEFAULT_INTERVAL_MS);
    const interval = Math.min(Math.max(requested || DEFAULT_INTERVAL_MS, MIN_INTERVAL_MS), MAX_INTERVAL_MS);
    const last = this.#trace.steps.length - 1;
    if (this.#index >= last) this.goTo(0);
    this.#parts.play.textContent = 'Pause';
    this.#parts.play.setAttribute('aria-pressed', 'true');
    this.#timer = setInterval(() => {
      if (this.#index >= last) {
        this.#stop();
        return;
      }
      this.goTo(this.#index + 1);
    }, interval);
  }

  #stop() {
    if (this.#timer) clearInterval(this.#timer);
    this.#timer = null;
    if (this.#parts) {
      this.#parts.play.textContent = 'Play';
      this.#parts.play.setAttribute('aria-pressed', 'false');
    }
  }

  #onKey = (event) => {
    if (!this.#trace) return;
    const origin = event.composedPath()[0];
    // Native controls already handle their own keys.
    if (origin instanceof HTMLInputElement) return;
    if (event.key === 'ArrowRight') this.#move(1);
    else if (event.key === 'ArrowLeft') this.#move(-1);
    else if (event.key === 'Home') this.#jump(0);
    else if (event.key === 'End') this.#jump(this.#trace.steps.length - 1);
    else if (event.key === ' ' && !(origin instanceof HTMLButtonElement)) {
      event.preventDefault();
      this.#toggle();
    }
  };
}

customElements.define('lc-array', LcArray);
customElements.define('lc-map', LcMap);
customElements.define('lc-trace', LcTrace);

export { LcArray, LcMap, LcTrace };
