// A news-image-daily entry (Node 22, standard library only): its image is the
// entry.png beside this file, and the program copies it to /output/entry.png.
// The image sums up the world news of Thursday 26 November 2026: six stories
// (Cairo tanker fire, Trump tariffs, Houthi attack on Riyadh, North Korea
// expelling the Swiss envoy, South Africa court ruling, NATO air watch)
// drawn as a front page with PIL.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = new URL('./entry.png', import.meta.url);
const dest = join(outDir, 'entry.png');

copyFileSync(src, dest);

// Validate what was copied: the gate takes a whole PNG of at most 1 MiB and
// 1024 by 1024 pixels, so refuse anything that does not meet it.
const buf = readFileSync(dest);
const isPng = buf.length > 8 && buf[0] === 0x89 && buf[1] === 0x50 && buf[2] === 0x4e && buf[3] === 0x47;
if (!isPng) {
  console.error('entry.png is not a PNG');
  process.exit(1);
}
if (statSync(dest).size > 1048576) {
  console.error('entry.png exceeds 1 MiB');
  process.exit(1);
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  console.error(`entry.png is ${width}x${height}, over the 1024x1024 limit`);
  process.exit(1);
}
