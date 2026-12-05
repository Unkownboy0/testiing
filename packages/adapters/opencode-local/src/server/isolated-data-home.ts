import fs from "node:fs";
import os from "node:os";
import path from "node:path";

/**
 * On Windows, OpenCode opens its log file (<XDG_DATA_HOME>/opencode/log/opencode.log)
 * exclusively. When the user's own OpenCode (TUI or background server) is running, or two
 * Geetorus agents run at once, every other OpenCode process dies with
 * "PermissionDenied: FileSystem.open (...opencode.log)".
 *
 * Give each Geetorus OpenCode process its own data home and copy the user's provider logins
 * in on every call, so re-logins on the host carry over. Returns the data home, or null when
 * isolation does not apply (non-Windows, or turned off with GEETORUS_OPENCODE_SHARED_DATA=on).
 */
export function prepareIsolatedOpenCodeDataHome(
  key: string,
  env: Record<string, string | undefined> = process.env,
): string | null {
  if (process.platform !== "win32") return null;
  if ((env.GEETORUS_OPENCODE_SHARED_DATA ?? "").toLowerCase() === "on") return null;
  const safeKey = key.replace(/[^A-Za-z0-9_.-]/g, "_") || "default";
  const dataHome = path.join(os.homedir(), ".geetorus", "opencode-data", safeKey);
  const openCodeDir = path.join(dataHome, "opencode");
  fs.mkdirSync(openCodeDir, { recursive: true });
  const hostDataHome = env.XDG_DATA_HOME || path.join(os.homedir(), ".local", "share");
  try {
    fs.copyFileSync(path.join(hostDataHome, "opencode", "auth.json"), path.join(openCodeDir, "auth.json"));
  } catch {
    // No host login yet: OpenCode reports it on the run.
  }
  return dataHome;
}
