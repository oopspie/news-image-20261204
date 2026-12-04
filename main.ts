// Copies the finished newspaper image into the checker output folder.
// Self-contained: only Node's built-in modules, no network, no randomness.

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_FILE_BYTES = 1048576;
const MAX_SIDE_PIXELS = 1024;

function fail(message: string): never {
  throw new Error(message);
}

function here(): string {
  return dirname(fileURLToPath(import.meta.url));
}

function measureImage(bytes: Buffer): { width: number; height: number } {
  if (bytes.length < PNG_SIGNATURE.length || !bytes.subarray(0, PNG_SIGNATURE.length).equals(PNG_SIGNATURE)) {
    fail("entry.png is not a PNG file (bad 8-byte signature)");
  }
  if (bytes.length < 33) {
    fail("entry.png is too short to contain a PNG IHDR chunk");
  }
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width > MAX_SIDE_PIXELS || height > MAX_SIDE_PIXELS) {
    fail(`entry.png is ${width}x${height}px, larger than the ${MAX_SIDE_PIXELS}px limit`);
  }
  return { width, height };
}

function main(): void {
  const folder = here();
  const source = resolve(folder, "entry.png");
  if (!existsSync(source)) {
    fail("entry.png is missing next to main.ts");
  }
  const info = statSync(source);
  if (info.size > MAX_FILE_BYTES) {
    fail(`entry.png is ${info.size} bytes, over the ${MAX_FILE_BYTES} byte limit`);
  }
  const payload = readFileSync(source);
  const size = measureImage(payload);

  const targetFolder = process.env.MAKEFUN_OUTPUT_DIR ? resolve(process.env.MAKEFUN_OUTPUT_DIR) : "/output";
  mkdirSync(targetFolder, { recursive: true });
  const target = join(targetFolder, "entry.png");
  copyFileSync(source, target);
  console.error(`copied entry.png (${info.size} bytes, ${size.width}x${size.height}px) to ${target}`);
}

main();
