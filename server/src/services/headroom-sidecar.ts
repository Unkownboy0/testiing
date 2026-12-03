// Headroom (Apache-2.0, github.com/headroomlabs-ai/headroom) context-compression proxy.
// Started in the background when the `headroom` CLI is installed; agents that use an
// API key are routed through it via buildGeetorusEnv. Disable with GEETORUS_HEADROOM=off.
import { spawn, type ChildProcess } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { logger } from "../middleware/logger.js";

let child: ChildProcess | null = null;

function findHeadroomBin(): string | null {
  if (process.env.HEADROOM_BIN) return process.env.HEADROOM_BIN;
  const exe = process.platform === "win32" ? "headroom.exe" : "headroom";
  const dirs = (process.env.PATH ?? "").split(path.delimiter);
  // pip --user installs scripts outside PATH on Windows.
  const appData = process.env.APPDATA;
  if (appData) {
    const pyRoot = path.join(appData, "Python");
    try {
      for (const v of fs.readdirSync(pyRoot)) dirs.push(path.join(pyRoot, v, "Scripts"));
    } catch {
      // no per-user Python installs
    }
  }
  for (const dir of dirs) {
    const candidate = path.join(dir, exe);
    if (dir && fs.existsSync(candidate)) return candidate;
  }
  return null;
}

async function isUp(url: string): Promise<boolean> {
  try {
    const res = await fetch(`${url}/health`, { signal: AbortSignal.timeout(1000) });
    return res.ok;
  } catch {
    return false;
  }
}

/** Start (or reuse) the Headroom proxy; sets GEETORUS_HEADROOM_URL when it is reachable. */
export async function startHeadroomSidecar(): Promise<void> {
  if (process.env.GEETORUS_HEADROOM === "off") return;
  const port = Number(process.env.GEETORUS_HEADROOM_PORT ?? 8787);
  const url = `http://127.0.0.1:${port}`;
  if (!(await isUp(url))) {
    const bin = findHeadroomBin();
    if (!bin) return;
    child = spawn(bin, ["proxy", "--host", "127.0.0.1", "--port", String(port)], {
      stdio: "ignore",
      windowsHide: true,
      // Headroom's anonymous usage beacon is on by default; keep this sidecar silent.
      env: { ...process.env, HEADROOM_BEACON: process.env.HEADROOM_BEACON ?? "off" },
    });
    child.on("error", (err) => logger.warn({ err }, "headroom sidecar failed to start"));
    child.on("exit", () => {
      child = null;
      delete process.env.GEETORUS_HEADROOM_URL;
    });
    const stop = () => child?.kill();
    process.once("exit", stop);
    let up = false;
    // Cold start (Python imports + ONNX model load) measured ~55s; startup does not wait on this.
    for (let i = 0; i < 600 && !up && child; i++) {
      await new Promise((r) => setTimeout(r, 500));
      up = await isUp(url);
    }
    if (!up) {
      stop();
      logger.warn("headroom sidecar did not become healthy; continuing without it");
      return;
    }
  }
  process.env.GEETORUS_HEADROOM_URL = url;
  logger.info({ url }, "headroom sidecar ready");
}
