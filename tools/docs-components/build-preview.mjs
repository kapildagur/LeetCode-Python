// Builds a local HTML preview of one Markdown page with the components enabled.
//
// Usage: node tools/docs-components/build-preview.mjs [page.md] [output-dir]
//
// The page is rendered with raw HTML allowed. The components, the images and the
// trace files that the page refers to are copied next to the output, so the
// trace fetches resolve. Serve the output folder over HTTP, because browsers
// refuse fetch() on file:// URLs, for example:
//
//   python3 -m http.server 8000 -d .tmp/docs-preview

import { copyFile, mkdir, readFile, writeFile } from 'node:fs/promises';
import { basename, dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

import MarkdownIt from 'markdown-it';

const here = dirname(fileURLToPath(import.meta.url));
const repo = resolve(here, '../..');
const COMPONENT_FILES = ['lc-trace.js', 'trace-model.js'];
const DEFAULT_PAGE = 'src/leetcode_python/daily/easy/E0001.md';

const [, , pageArg = DEFAULT_PAGE, outArg = '.tmp/docs-preview'] = process.argv;
const source = resolve(repo, pageArg);
const out = resolve(repo, outArg);
const sourceDir = dirname(source);

const markdown = await readFile(source, 'utf8');
const body = new MarkdownIt({ html: true }).render(markdown);
const title = /<h1[^>]*>(.*?)<\/h1>/s.exec(body)?.[1].replace(/<[^>]+>/g, '') ?? basename(source);

// Relative references (images, trace sources) are copied from the page's folder.
const references = new Set();
for (const match of body.matchAll(/(?:src|href)="([^"]+)"/g)) {
  const ref = match[1];
  if (!/^(https?:|\/|#|data:)/.test(ref)) references.add(ref);
}

await mkdir(join(out, 'components'), { recursive: true });
for (const file of COMPONENT_FILES) {
  await copyFile(join(here, file), join(out, 'components', file));
}
for (const ref of references) {
  const target = join(out, ref);
  await mkdir(dirname(target), { recursive: true });
  await copyFile(join(sourceDir, ref), target);
}

const page = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${title}</title>
<style>
  body {
    max-width: 860px;
    margin: 32px auto;
    padding: 0 20px;
    font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
    font-size: 16px;
    line-height: 1.55;
    color: #202124;
  }
  img { max-width: 100%; height: auto; }
  table { border-collapse: collapse; margin: 12px 0; }
  th, td { border: 1px solid #dadce0; padding: 6px 10px; text-align: left; }
  th { background: #f1f3f4; }
  pre { background: #f6f8fa; padding: 12px; overflow-x: auto; border-radius: 6px; }
  code { font-family: Menlo, Consolas, monospace; font-size: 14px; }
  lc-trace { margin: 16px 0; }
</style>
<script type="module" src="components/lc-trace.js"></script>
</head>
<body>
${body}
</body>
</html>
`;

const outFile = join(out, basename(source).replace(/\.md$/, '.html'));
await writeFile(outFile, page, 'utf8');
console.log(`Preview written to ${outFile}`);
console.log(`Copied ${references.size} referenced file(s) and ${COMPONENT_FILES.length} component file(s).`);
