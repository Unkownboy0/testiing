import assert from "node:assert/strict";
import { stdin } from "node:process";
import { performance } from "node:perf_hooks";
import { compactToolJson } from "../packages/goe/src/index.ts";

stdin.setEncoding("utf8");
let original = "";
for await (const chunk of stdin) original += chunk;
const projects = JSON.parse(original);
assert.ok(Array.isArray(projects) && projects.length > 0);

const start = performance.now();
const optimized = compactToolJson(original);
const compressionMs = performance.now() - start;
assert.deepEqual(JSON.parse(optimized), projects);
assert.ok(compactToolJson(optimized) === optimized);
const originalBytes = Buffer.byteLength(original);
const optimizedBytes = Buffer.byteLength(optimized);
console.log(JSON.stringify({
  projects: projects.length,
  originalBytes,
  optimizedBytes,
  savedPercent: 100 * (1 - optimizedBytes / originalBytes),
  compressionMs,
  equivalent: true,
}, null, 2));
