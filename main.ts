// news-image-20261205 entry (Node 22, standard library only).
// The image is entry.png beside this file: a newspaper front page drawn for
// Saturday 5 December 2026. This program copies it to the output directory
// byte for byte, then reports on stderr if the copy would fail the gate's
// size limits (at most 1 MiB, at most 1024 by 1024 pixels).
//
// Run locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, 'entry.png');
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const target = join(outDir, 'entry.png');

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

// Gate sanity check on the bytes just written: PNG magic, IHDR size, byte cap,
// and a whole file (the IEND chunk must be the last 12 bytes).
const bytes = readFileSync(target);
const problems: string[] = [];
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!pngMagic.every((v, i) => bytes[i] === v)) problems.push('not a PNG');
if (bytes.length > 1048576) problems.push(`too large: ${bytes.length} bytes`);
if (bytes.length < 12 || bytes.subarray(-8, -4).toString() !== 'IEND' ||
    bytes[bytes.length - 4] !== 0xae || bytes[bytes.length - 3] !== 0x42 ||
    bytes[bytes.length - 2] !== 0x60 || bytes[bytes.length - 1] !== 0x82) {
  problems.push('no IEND chunk at the end of the file');
}
if (bytes.length >= 24 && bytes.subarray(12, 16).toString() === 'IHDR') {
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width > 1024 || height > 1024) problems.push(`too big: ${width}x${height}`);
}
if (!existsSync(source)) problems.push('entry.png missing from the repository');
if (statSync(target).size !== statSync(source).size) problems.push('copy size mismatch');
for (const p of problems) console.error(`main.ts: ${p}`);
