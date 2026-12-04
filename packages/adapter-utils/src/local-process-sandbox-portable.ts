// Built-in workspace write confinement for Windows and macOS, using only what the OS ships.
// Linux keeps the Bubblewrap path in local-process-sandbox.ts.
//
// - Windows: Mandatory Integrity Control. The agent starts from a copy of cmd.exe labeled
//   Low integrity, so it and every child (git, shells, node) run at Low and cannot write to
//   anything labeled Medium (the default for user files). Only the workspace and the run's
//   managed paths are relabeled Low. Reads are NOT confined on Windows.
// - macOS: Seatbelt via `sandbox-exec`. All writes are denied except the workspace, the
//   managed paths and the system temp/dev locations tools need.
import { execFile } from "node:child_process";
import fs from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import type { LocalProcessSandboxOptions } from "./local-process-sandbox.js";

function run(command: string, args: string[]): Promise<void> {
  return new Promise((resolve, reject) => {
    execFile(command, args, { windowsHide: true, timeout: 10 * 60_000 }, (err, _stdout, stderr) =>
      err ? reject(new Error(`${path.basename(command)} failed: ${stderr || err.message}`)) : resolve(),
    );
  });
}

/** Writable roots for the sandbox: the workspace plus every rw managed/extra path. */
export function sandboxWritableRoots(options: LocalProcessSandboxOptions): string[] {
  const roots = [options.workspaceDir, options.homeDir ?? null];
  for (const entry of [...(options.managedPaths ?? []), ...(options.extraPaths ?? [])]) {
    if (entry.access === "rw") roots.push(entry.path);
  }
  return [...new Set(roots.filter((p): p is string => typeof p === "string" && p.trim().length > 0))].map(
    (p) => path.resolve(p),
  );
}

let lowCmdPromise: Promise<string> | null = null;
/** A Low-integrity copy of cmd.exe; processes it starts inherit Low integrity. */
function lowIntegrityCmd(): Promise<string> {
  lowCmdPromise ??= (async () => {
    const dir = path.join(os.tmpdir(), "geetorus-low-integrity");
    const target = path.join(dir, "cmd.exe");
    await fs.mkdir(dir, { recursive: true });
    const system = path.join(process.env.SystemRoot ?? process.env.WINDIR ?? "C:\\Windows", "System32", "cmd.exe");
    await fs.copyFile(system, target);
    await run("icacls", [target, "/setintegritylevel", "low"]);
    return target;
  })().catch((err) => {
    lowCmdPromise = null;
    throw err;
  });
  return lowCmdPromise;
}

const labeledRoots = new Set<string>();
async function labelLowIntegrity(dir: string): Promise<void> {
  if (labeledRoots.has(dir)) return;
  await fs.mkdir(dir, { recursive: true });
  // (OI)(CI) makes new children inherit Low; /T relabels what already exists.
  await run("icacls", [dir, "/setintegritylevel", "(OI)(CI)low", "/T", "/C", "/Q"]);
  labeledRoots.add(dir);
}

/**
 * Label the writable roots Low and return the Low-integrity cmd.exe to launch through
 * (`<cmd> /d /s /c "<command line>"`).
 */
export async function prepareWindowsLowIntegrity(options: LocalProcessSandboxOptions): Promise<string> {
  for (const root of sandboxWritableRoots(options)) await labelLowIntegrity(root);
  return lowIntegrityCmd();
}

function seatbeltString(value: string): string {
  return `"${value.replace(/\\/g, "\\\\").replace(/"/g, '\\"')}"`;
}

/** Seatbelt profile: allow everything except writes outside the writable roots. */
export function buildSeatbeltProfile(writableRoots: string[]): string {
  const allowed = [...writableRoots, "/private/tmp", "/private/var/folders", os.tmpdir()];
  return [
    "(version 1)",
    "(allow default)",
    "(deny file-write*)",
    "(allow file-write*",
    ...allowed.map((root) => `  (subpath ${seatbeltString(root)})`),
    '  (literal "/dev/null") (literal "/dev/zero") (literal "/dev/dtracehelper")',
    '  (regex #"^/dev/tty") (regex #"^/dev/fd/"))',
  ].join("\n");
}

export async function buildMacSeatbeltSpawnTarget(input: {
  executable: string;
  args: string[];
  cwd: string;
  options: LocalProcessSandboxOptions;
}): Promise<{ command: string; args: string[]; cwd: string }> {
  // Seatbelt matches resolved paths (/var -> /private/var), so realpath each root.
  const roots: string[] = [];
  for (const root of sandboxWritableRoots(input.options)) {
    await fs.mkdir(root, { recursive: true });
    roots.push(await fs.realpath(root));
  }
  return {
    command: "/usr/bin/sandbox-exec",
    args: ["-p", buildSeatbeltProfile(roots), input.executable, ...input.args],
    cwd: input.cwd,
  };
}
