import fs from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import { afterAll, describe, expect, it } from "vitest";
import { buildSeatbeltProfile, sandboxWritableRoots } from "./local-process-sandbox-portable.js";
import { runChildProcess } from "./server-utils.js";

const tempDirs: string[] = [];
afterAll(async () => {
  await Promise.all(tempDirs.map((dir) => fs.rm(dir, { recursive: true, force: true })));
});

describe("portable local process sandbox", () => {
  it("collects the workspace, home and rw paths as writable roots", () => {
    const roots = sandboxWritableRoots({
      workspaceDir: "/w",
      homeDir: "/h",
      managedPaths: [
        { path: "/rw", access: "rw" },
        { path: "/ro", access: "ro" },
      ],
      extraPaths: [{ path: "/w", access: "rw" }],
    });
    expect(roots).toEqual([path.resolve("/w"), path.resolve("/h"), path.resolve("/rw")]);
  });

  it("builds a Seatbelt profile that denies writes outside the roots", () => {
    const profile = buildSeatbeltProfile(['/Users/a/my "ws"']);
    expect(profile).toContain("(deny file-write*)");
    expect(profile).toContain('(subpath "/Users/a/my \\"ws\\"")');
    expect(profile.indexOf("(deny file-write*)")).toBeLessThan(profile.indexOf("(allow file-write*"));
  });

  it.runIf(process.platform === "win32")(
    "Windows: confines child writes to the workspace (low integrity)",
    async () => {
      const root = await fs.mkdtemp(path.join(os.tmpdir(), "geetorus-lowil-test-"));
      tempDirs.push(root);
      const workspace = path.join(root, "workspace");
      const outside = path.join(root, "outside");
      await fs.mkdir(workspace, { recursive: true });
      await fs.mkdir(outside, { recursive: true });
      const script = [
        "const fs=require('fs');",
        `try{fs.writeFileSync(${JSON.stringify(path.join(workspace, "in.txt"))},'ok');console.log('IN_OK')}catch(e){console.log('IN_FAIL',e.code)}`,
        `try{fs.writeFileSync(${JSON.stringify(path.join(outside, "out.txt"))},'x');console.log('OUT_OK')}catch(e){console.log('OUT_FAIL',e.code)}`,
      ].join("");
      let stdout = "";
      const result = await runChildProcess("lowil-test", process.execPath, ["-e", script], {
        cwd: workspace,
        env: process.env as Record<string, string>,
        timeoutSec: 60,
        graceSec: 5,
        onLog: async (stream, chunk) => {
          if (stream === "stdout") stdout += chunk;
        },
        localProcessSandbox: { workspaceDir: workspace, filesystemScope: "workspace" },
      });
      expect(result.exitCode).toBe(0);
      expect(stdout).toContain("IN_OK");
      expect(stdout).toContain("OUT_FAIL EPERM");
      await expect(fs.access(path.join(outside, "out.txt"))).rejects.toThrow();
    },
    120_000,
  );

  it.runIf(process.platform !== "linux")("refuses network scopes off Linux", async () => {
    await expect(
      runChildProcess("net-scope-test", process.execPath, ["-e", "0"], {
        cwd: os.tmpdir(),
        env: process.env as Record<string, string>,
        timeoutSec: 30,
        graceSec: 5,
        onLog: async () => {},
        localProcessSandbox: { workspaceDir: os.tmpdir(), filesystemScope: "workspace", networkScope: "deny" },
      }),
    ).rejects.toThrow(/only on Linux/);
  });
});
