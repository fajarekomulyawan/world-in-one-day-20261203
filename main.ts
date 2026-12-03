// Hand-in program for the news-image-20261203 entry.
//
// entry.png is the entry: a newspaper front page summing up
// Thursday 3 December 2026 in one picture — 60 stories across a
// lead, two secondaries, thirteen illustrated cards, a pinned
// world map, a numbers panel and a 44-line index. The Pillow
// script build_page.py in this repo draws that page; this small
// program performs the delivery the bounty specifies, copying
// entry.png unchanged into the output directory: /output by
// default, or $MAKEFUN_OUTPUT_DIR when the grader sets it.
//
//   MAKEFUN_OUTPUT_DIR=out node main.ts
//
// Node 22, standard library only, no network access.

import { copyFileSync, mkdirSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const repoDir = fileURLToPath(new URL('.', import.meta.url));
const pngPath = join(repoDir, 'entry.png');
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const targetPath = join(outDir, 'entry.png');

const bytes = statSync(pngPath).size;
if (bytes === 0) {
  throw new Error('entry.png is empty — run build_page.py first');
}

mkdirSync(outDir, { recursive: true });
copyFileSync(pngPath, targetPath);
console.log(`entry.png (${bytes} bytes) -> ${targetPath}`);
