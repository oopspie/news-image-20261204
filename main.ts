// Entry point for the news-image grader.
//
// What this does, in one sentence: it takes the finished newspaper
// image that already sits next to this file and drops an identical
// copy into the grader's output folder, after sanity-checking the
// image first so a corrupt or oversized file fails noisily instead
// of being graded silently.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// The eight bytes every PNG file starts with.
const PNG_SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;

const folderHere = dirname(fileURLToPath(import.meta.url));
const picturePath = join(folderHere, "entry.png");

const pictureBytes = readFileSync(picturePath);
const pictureSize = statSync(picturePath).size;

// A PNG must be at least long enough to hold its signature plus the
// IHDR chunk header and its width/height fields.
if (pictureBytes.length < 33) {
  throw new Error(`entry.png is too short to be a PNG (${pictureBytes.length} bytes)`);
}

for (let i = 0; i < PNG_SIGNATURE.length; i++) {
  if (pictureBytes[i] !== PNG_SIGNATURE[i]) {
    throw new Error("entry.png does not start with the PNG magic bytes");
  }
}

if (pictureSize > MAX_BYTES) {
  throw new Error(`entry.png is ${pictureSize} bytes, over the ${MAX_BYTES} byte limit`);
}

// The IHDR chunk stores the width at bytes 16-19 and the height at
// bytes 20-23, both big-endian. Read them straight from the header.
const pictureWidth = pictureBytes.readUInt32BE(16);
const pictureHeight = pictureBytes.readUInt32BE(20);

if (pictureWidth > MAX_SIDE || pictureHeight > MAX_SIDE) {
  throw new Error(
    `entry.png is ${pictureWidth}x${pictureHeight}, over the ${MAX_SIDE}x${MAX_SIDE} limit`,
  );
}

const destinationFolder = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(destinationFolder, { recursive: true });

const destinationPath = join(destinationFolder, "entry.png");
copyFileSync(picturePath, destinationPath);

console.error(
  `Copied entry.png (${pictureSize} bytes, ${pictureWidth}x${pictureHeight}) to ${destinationPath}`,
);
