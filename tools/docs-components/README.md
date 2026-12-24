# Docs components

Interactive walkthroughs for the Markdown write-ups. A page shows a static figure
first, then a `<lc-trace>` element that steps through the same states. The static
figure is what GitHub shows, because GitHub removes scripts and custom elements.

The components are plain web components. They have no dependencies and need no build
step.

## Files

| File | Purpose |
| --- | --- |
| `lc-trace.js` | Defines `lc-trace`, `lc-array` and `lc-map`. |
| `trace-model.js` | Validates trace data and computes the step, legend and labels. It has no DOM code. |
| `build-preview.mjs` | Renders one Markdown page with the components enabled, for local viewing. |
| `test/trace-model.test.mjs` | Unit tests for the model. |
| `test/e2e.test.mjs` | Browser tests of the components in Chromium. |
| `test/fixture.html` | The page the browser tests load. |

## Components

### `lc-trace`

Steps through a trace. It shows the array, the optional map, the caption, the controls
and the legend.

| Attribute | Meaning |
| --- | --- |
| `src` | URL of a trace file, relative to the page. |
| `step` | Index of the first step to show, from `0`. Default `0`. |
| `interval` | Milliseconds between steps while playing, from `300` to `10000`. Default `1600`. |
| `theme` | `light`, `dark`, `board` or `auto`. Default `auto`, which follows the system setting. |

Without `src`, the trace is read from a child script element:

```html
<lc-trace>
  <script type="application/json">{ "version": 1, "title": "...", "steps": [] }</script>
</lc-trace>
```

Controls: Prev, Play or Pause, Next, a slider and the step counter. The arrow keys move
one step, Home and End jump to the ends, and Space plays or pauses. The caption is
announced when it changes.

### `lc-array`

Draws a row of cells with pointers and indexes. Set the `cells` property to an array of
`{ value, role, pointer }` objects. Use it on its own when a page needs one array and no
controls.

### `lc-map`

Draws a key to value table. Set the `header` and `entries` properties. Each entry is
`{ key, value, role }`.

## Trace file

A trace file holds one approach. The file is JSON with these fields:

| Field | Type | Rule |
| --- | --- | --- |
| `version` | number | Must be `1`. |
| `title` | string | Shown above the board. |
| `legend` | list | Optional. Each item is `{ role, label }`. Without it, the legend is built from the roles that appear. |
| `steps` | list | From 1 to 200 steps. |

Each step has these fields:

| Field | Type | Rule |
| --- | --- | --- |
| `caption` | string | Required. Shown under the board. |
| `note` | string | Optional. Shown below the caption. |
| `cells` | list | From 1 to 64 cells. Each cell is `{ value, role, pointer }`. |
| `map` | object | Optional. `{ header, entries }`, with up to 64 entries. |

`value` is a number or a string. `role` is one of `plain`, `i`, `j`, `match` and
`stored`, and it defaults to `plain`. `pointer` is a label of up to 4 characters, such
as `i`.

A file that breaks these rules does not render. The component shows the path of the
bad field and the bad value, for example:

```text
trace.steps[0].cells[0].role: expected one of plain, i, j, match, stored; got "red"
```

## Roles and colours

Each role has one meaning in every figure, and the colour and the pointer label both
carry it, so the meaning does not rely on colour alone.

| Role | Meaning | Light and board fill | Dark fill |
| --- | --- | --- | --- |
| `plain` | Not part of the current step. | Surface colour | Surface colour |
| `i` | The current index. | Orange `#eb6834` | Orange `#d95926` |
| `j` | The second index. | Blue `#2a78d6` | Blue `#3987e5` |
| `match` | A matching pair, or an entry found in the map. | Aqua `#1baf7a` | Aqua `#199e70` |
| `stored` | An entry stored in the map at this step. | Violet `#6250d6` | Violet `#9085e9` |

The fills come from the categorical slots of the data-viz reference palette, which
passes the colour-blindness and contrast checks in both modes. The validator is
`scripts/validate_palette.js` in the dataviz skill. Text on a fill is near-black, except
on the light violet, which takes white.

## Themes

The `theme` attribute sets the colour variables of one component, and the variables
pass into its children. The themes are:

| Theme | Use |
| --- | --- |
| `light` | White surfaces, for printing and bright pages. |
| `dark` | Dark grey surfaces, for dark pages. |
| `board` | A green baize surface with cream cells and a wooden frame. |
| `auto` | Light, or dark when the system asks for a dark scheme. |

The role colours stay the same in every theme, so a reader who learns one figure can
read another.

## Accessibility

- Each control is a button with a label, and the Play button reports its state with
  `aria-pressed`.
- The caption and the step counter are live regions.
- Cells have a text description, such as `index 1, value 2, matching pair`.
- The component is focusable, and it shows a focus ring.
- Animation is removed when the system asks for reduced motion.

## Using the components in a page

Add the script once, then place one element per walkthrough:

```html
<script type="module" src="components/lc-trace.js"></script>
<lc-trace src="E0001-brute-force.trace.json"></lc-trace>
```

In a Markdown file, the page needs `lc-trace` allowed as raw HTML. The repository
already allows it in `.markdownlint.jsonc`.

## Previewing a page

```bash
make docs-preview
python3 -m http.server 8000 -d .tmp/docs-preview
```

Open `http://localhost:8000/E0001.html`. The server is needed because browsers refuse
`fetch()` on `file://` URLs.

## Tests

```bash
make test-components
```

The model tests check each validation rule, the step limits and the legend. The browser
tests load the fixture page in Chromium, then check stepping, the keyboard, playback,
the error messages, inline traces and the themes. Set `LC_CHROME` to a Chromium or
Chrome binary when `/usr/bin/google-chrome` does not exist.
