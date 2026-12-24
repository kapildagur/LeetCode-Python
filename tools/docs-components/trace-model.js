// Data model for the trace components. Pure functions only, so the rules
// can be tested without a browser.

export const TRACE_VERSION = 1;

// Each role has one meaning in every figure. The colours live in the stylesheet.
export const ROLES = Object.freeze(['plain', 'i', 'j', 'match', 'stored']);

// Input size limits. A trace larger than these is refused, so a bad file cannot
// make the page build thousands of elements.
export const MAX_STEPS = 200;
export const MAX_CELLS = 64;
export const MAX_ENTRIES = 64;
export const MAX_POINTER_LENGTH = 4;

function fail(path, value, reason) {
  throw new TypeError(`${path}: ${reason}; got ${JSON.stringify(value)}`);
}

function isObject(value) {
  return typeof value === 'object' && value !== null && !Array.isArray(value);
}

function requireString(object, key, path, { optional = false } = {}) {
  const value = object[key];
  if (optional && value === undefined) return;
  if (typeof value !== 'string') fail(`${path}.${key}`, value, 'expected a string');
}

function requireRole(value, path) {
  if (!ROLES.includes(value)) {
    fail(path, value, `expected one of ${ROLES.join(', ')}`);
  }
}

function requireList(value, path, max, minimum) {
  if (!Array.isArray(value)) fail(path, value, 'expected a list');
  if (value.length < minimum || value.length > max) {
    fail(path, value.length, `expected between ${minimum} and ${max} items`);
  }
}

function validateCell(cell, path) {
  if (!isObject(cell)) fail(path, cell, 'expected an object');
  const { value } = cell;
  if (typeof value !== 'number' && typeof value !== 'string') {
    fail(`${path}.value`, value, 'expected a number or a string');
  }
  const role = cell.role ?? 'plain';
  requireRole(role, `${path}.role`);
  if (cell.pointer !== undefined) {
    if (typeof cell.pointer !== 'string' || cell.pointer.length === 0) {
      fail(`${path}.pointer`, cell.pointer, 'expected a non-empty string');
    }
    if (cell.pointer.length > MAX_POINTER_LENGTH) {
      fail(`${path}.pointer`, cell.pointer, `expected at most ${MAX_POINTER_LENGTH} characters`);
    }
  }
}

function validateEntry(entry, path) {
  if (!isObject(entry)) fail(path, entry, 'expected an object');
  if (typeof entry.key !== 'number' && typeof entry.key !== 'string') {
    fail(`${path}.key`, entry.key, 'expected a number or a string');
  }
  if (typeof entry.value !== 'number' && typeof entry.value !== 'string') {
    fail(`${path}.value`, entry.value, 'expected a number or a string');
  }
  requireRole(entry.role ?? 'plain', `${path}.role`);
}

function validateStep(step, path) {
  if (!isObject(step)) fail(path, step, 'expected an object');
  requireString(step, 'caption', path);
  requireString(step, 'note', path, { optional: true });
  requireList(step.cells, `${path}.cells`, MAX_CELLS, 1);
  step.cells.forEach((cell, k) => validateCell(cell, `${path}.cells[${k}]`));
  if (step.map !== undefined) {
    if (!isObject(step.map)) fail(`${path}.map`, step.map, 'expected an object');
    requireString(step.map, 'header', `${path}.map`);
    requireList(step.map.entries, `${path}.map.entries`, MAX_ENTRIES, 0);
    step.map.entries.forEach((entry, k) => validateEntry(entry, `${path}.map.entries[${k}]`));
  }
}

/**
 * Checks a trace object and returns it unchanged.
 *
 * Throws a TypeError that names the field and the bad value.
 */
export function validateTrace(trace) {
  if (!isObject(trace)) fail('trace', trace, 'expected an object');
  if (trace.version !== TRACE_VERSION) {
    fail('trace.version', trace.version, `expected ${TRACE_VERSION}`);
  }
  requireString(trace, 'title', 'trace');
  if (trace.legend !== undefined) {
    requireList(trace.legend, 'trace.legend', ROLES.length, 0);
    trace.legend.forEach((item, k) => {
      if (!isObject(item)) fail(`trace.legend[${k}]`, item, 'expected an object');
      requireRole(item.role, `trace.legend[${k}].role`);
      requireString(item, 'label', `trace.legend[${k}]`);
    });
  }
  requireList(trace.steps, 'trace.steps', MAX_STEPS, 1);
  trace.steps.forEach((step, k) => validateStep(step, `trace.steps[${k}]`));
  return trace;
}

/**
 * Returns a step index inside 0 to count - 1.
 *
 * A value that is not a number maps to 0, so a bad attribute never breaks the viewer.
 */
export function clampStep(step, count) {
  if (!Number.isInteger(count) || count < 1) {
    throw new RangeError(`count: expected a positive integer; got ${JSON.stringify(count)}`);
  }
  if (typeof step !== 'number' || Number.isNaN(step)) return 0;
  return Math.min(Math.max(Math.trunc(step), 0), count - 1);
}

/** Returns the text shown next to the controls, for example "Step 2 of 3". */
export function stepText(index, count) {
  return `Step ${index + 1} of ${count}`;
}

/**
 * Returns the legend entries for a trace.
 *
 * Uses the legend the trace gives. Without one, every role the steps use gets
 * its default label, in the order of ROLES.
 */
export function legendFor(trace) {
  if (trace.legend !== undefined) return trace.legend;
  const used = new Set();
  for (const step of trace.steps) {
    step.cells.forEach((cell) => used.add(cell.role ?? 'plain'));
    step.map?.entries.forEach((entry) => used.add(entry.role ?? 'plain'));
  }
  return ROLES.filter((role) => role !== 'plain' && used.has(role)).map((role) => ({
    role,
    label: DEFAULT_LABEL[role],
  }));
}

export const DEFAULT_LABEL = Object.freeze({
  i: 'current index',
  j: 'second index',
  match: 'matching pair or found entry',
  stored: 'entry stored in the map',
});
