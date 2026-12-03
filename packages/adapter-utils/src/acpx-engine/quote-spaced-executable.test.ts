import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { afterAll, describe, expect, it } from "vitest";
import { quoteSpacedExecutablePath } from "./execute.js";

// Directory name contains a space on purpose: that is the failure being guarded.
const root = fs.mkdtempSync(path.join(os.tmpdir(), "acpx quote "));
const bin = path.join(root, "node_modules", ".bin");
const script = path.join(root, "node_modules", "pkg", "dist", "index.js");
fs.mkdirSync(bin, { recursive: true });
fs.mkdirSync(path.dirname(script), { recursive: true });
fs.writeFileSync(script, "");
const shim = path.join(bin, "tool.cmd");
fs.writeFileSync(shim, '@ECHO off\r\n  node  "%~dp0\\..\\pkg\\dist\\index.js" %*\r\n');
const plain = path.join(bin, "tool");
fs.writeFileSync(plain, "");
afterAll(() => fs.rmSync(root, { recursive: true, force: true }));

const quote = (p: string) => JSON.stringify(p.replaceAll("\\", "/"));

describe("quoteSpacedExecutablePath", () => {
  it("leaves commands without whitespace or already quoted untouched", () => {
    expect(quoteSpacedExecutablePath("codex-acp")).toBe("codex-acp");
    expect(quoteSpacedExecutablePath(null)).toBeNull();
    expect(quoteSpacedExecutablePath('"a b" --x')).toBe('"a b" --x');
  });

  it("leaves non-existent spaced strings (user command lines) untouched", () => {
    expect(quoteSpacedExecutablePath("codex-acp --flag value")).toBe("codex-acp --flag value");
  });

  it("quotes an existing spaced executable path", () => {
    expect(quoteSpacedExecutablePath(plain, "linux")).toBe(quote(plain));
  });

  it("launches npm .cmd shims via node on Windows to avoid shell re-splitting", () => {
    expect(quoteSpacedExecutablePath(shim, "win32")).toBe(
      [process.execPath, script].map(quote).join(" "),
    );
  });

  it("does not rewrite .cmd shims on non-Windows platforms", () => {
    expect(quoteSpacedExecutablePath(shim, "linux")).toBe(quote(shim));
  });
});
