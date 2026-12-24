import { test, describe } from 'node:test';
import assert from 'node:assert/strict';

import {
  MAX_CELLS,
  MAX_STEPS,
  clampStep,
  legendFor,
  stepText,
  validateTrace,
} from '../trace-model.js';

function minimalTrace(overrides = {}) {
  return {
    version: 1,
    title: 'Two Sum',
    steps: [
      {
        caption: 'Step 1',
        cells: [{ value: 3, role: 'i', pointer: 'i' }, { value: 2 }],
      },
    ],
    ...overrides,
  };
}

describe('validateTrace', () => {
  test('accepts a minimal trace and returns it unchanged', () => {
    const trace = minimalTrace();
    assert.equal(validateTrace(trace), trace);
  });

  test('accepts a map and a legend on a step', () => {
    const trace = minimalTrace({
      legend: [{ role: 'stored', label: 'stored entry' }],
      steps: [
        {
          caption: 'Step 1',
          note: 'Store 3 => 0.',
          cells: [{ value: 3, role: 'i' }],
          map: { header: 'seen', entries: [{ key: 3, value: 0, role: 'stored' }] },
        },
      ],
    });
    assert.doesNotThrow(() => validateTrace(trace));
  });

  test('rejects a missing or wrong version', () => {
    assert.throws(() => validateTrace(minimalTrace({ version: 2 })), /trace\.version: expected 1/);
    assert.throws(() => validateTrace(minimalTrace({ version: undefined })), /trace\.version/);
  });

  test('names the field and the value of a bad role', () => {
    const trace = minimalTrace();
    trace.steps[0].cells[0].role = 'red';
    assert.throws(
      () => validateTrace(trace),
      /trace\.steps\[0\]\.cells\[0\]\.role: expected one of plain, i, j, match, stored; got "red"/,
    );
  });

  test('rejects an empty steps list and a list over the limit', () => {
    assert.throws(() => validateTrace(minimalTrace({ steps: [] })), /trace\.steps: expected between 1/);
    const many = Array.from({ length: MAX_STEPS + 1 }, () => minimalTrace().steps[0]);
    assert.throws(() => validateTrace(minimalTrace({ steps: many })), /trace\.steps/);
  });

  test('rejects too many cells on one step', () => {
    const cells = Array.from({ length: MAX_CELLS + 1 }, () => ({ value: 0 }));
    const trace = minimalTrace();
    trace.steps[0].cells = cells;
    assert.throws(() => validateTrace(trace), /cells: expected between 1 and 64 items/);
  });

  test('rejects a cell value that is neither a number nor a string', () => {
    const trace = minimalTrace();
    trace.steps[0].cells[0].value = null;
    assert.throws(() => validateTrace(trace), /value: expected a number or a string; got null/);
  });

  test('rejects a pointer that is empty or too long', () => {
    const empty = minimalTrace();
    empty.steps[0].cells[0].pointer = '';
    assert.throws(() => validateTrace(empty), /pointer: expected a non-empty string/);

    const long = minimalTrace();
    long.steps[0].cells[0].pointer = 'index';
    assert.throws(() => validateTrace(long), /pointer: expected at most 4 characters/);
  });

  test('rejects a map entry with a bad key type', () => {
    const trace = minimalTrace();
    trace.steps[0].map = { header: 'seen', entries: [{ key: true, value: 0 }] };
    assert.throws(() => validateTrace(trace), /map\.entries\[0\]\.key: expected a number or a string/);
  });

  test('rejects a step without a caption', () => {
    const trace = minimalTrace();
    delete trace.steps[0].caption;
    assert.throws(() => validateTrace(trace), /caption: expected a string/);
  });

  test('rejects input that is not an object', () => {
    assert.throws(() => validateTrace(null), /trace: expected an object; got null/);
    assert.throws(() => validateTrace([]), /trace: expected an object/);
  });
});

describe('clampStep', () => {
  test('keeps an index inside the range', () => {
    assert.equal(clampStep(0, 3), 0);
    assert.equal(clampStep(2, 3), 2);
  });

  test('moves an out of range index to the nearest end', () => {
    assert.equal(clampStep(-1, 3), 0);
    assert.equal(clampStep(9, 3), 2);
  });

  test('truncates a fraction', () => {
    assert.equal(clampStep(1.9, 3), 1);
  });

  test('maps a value that is not a number to the first step', () => {
    assert.equal(clampStep(Number.NaN, 3), 0);
    assert.equal(clampStep('2', 3), 0);
    assert.equal(clampStep(undefined, 3), 0);
  });

  test('refuses a count that is not a positive integer', () => {
    assert.throws(() => clampStep(0, 0), RangeError);
    assert.throws(() => clampStep(0, 1.5), RangeError);
  });
});

describe('stepText', () => {
  test('counts from one for the reader', () => {
    assert.equal(stepText(0, 3), 'Step 1 of 3');
    assert.equal(stepText(2, 3), 'Step 3 of 3');
  });
});

describe('legendFor', () => {
  test('returns the legend the trace gives', () => {
    const legend = [{ role: 'i', label: 'current element' }];
    assert.deepEqual(legendFor(minimalTrace({ legend })), legend);
  });

  test('builds a default legend from the roles that appear, in order', () => {
    const trace = minimalTrace();
    trace.steps[0].cells.push({ value: 4, role: 'match' });
    trace.steps[0].map = { header: 'seen', entries: [{ key: 3, value: 0, role: 'stored' }] };
    assert.deepEqual(
      legendFor(trace).map((item) => item.role),
      ['i', 'match', 'stored'],
    );
  });

  test('leaves out plain cells from the default legend', () => {
    assert.deepEqual(legendFor(minimalTrace()).map((item) => item.role), ['i']);
  });
});
