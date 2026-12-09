// Add the shared adapter to maintained release routes, without hand-editing
// the legacy export directories. Run only against the packaged release.
import { readFile, writeFile } from 'node:fs/promises';
import { join } from 'node:path';
const root = process.argv[2];
if (!root) throw new Error('Packaged release directory is required');
for (const route of ['index.html', 'blog/index.html', 'blog/plan-your-strength-training-week/index.html', 'privacy-policy/index.html']) {
  const file = join(root, route);
  const html = await readFile(file, 'utf8');
  if (!html.includes('id="navLinks"')) throw new Error(`Navigation missing: ${route}`);
  const assets = '<link rel="stylesheet" href="/assets/tib-navigation.css">\n<script defer src="/assets/tib-navigation.js"></script>\n';
  await writeFile(file, html.replace('</head>', `${assets}</head>`));
}
