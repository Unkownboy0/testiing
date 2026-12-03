import { describe, expect, it } from "vitest";
import {
  applyUniversalTokenControl,
  compressTextPayload,
  CONCISE_OUTPUT_DIRECTIVE,
} from "./token-control.js";

describe("token-control", () => {
  it("compresses repeated log lines and large payloads by 70%+", () => {
    const repeatedLogs = Array.from({ length: 150 }, () => "INFO: compiling module src/index.ts...").join("\n");
    const compressed = compressTextPayload(repeatedLogs);
    expect(compressed.length).toBeLessThan(repeatedLogs.length * 0.15);
    expect(compressed).toContain("repeated 149 more times");
  });

  it("attaches concise output directive and compresses adapter context", () => {
    const largeLogs = Array.from({ length: 100 }, () => "DEBUG: heartbeat tick ok").join("\n");
    const { context, stats } = applyUniversalTokenControl({
      issueId: "ISS-1",
      logs: largeLogs,
      items: Array.from({ length: 60 }, (_, i) => `item-${i}`),
    });

    expect(stats.enabled).toBe(true);
    expect(stats.savedPercent).toBeGreaterThanOrEqual(70);
    expect(context.geetorusTokenControlDirective).toBe(CONCISE_OUTPUT_DIRECTIVE);
  });

  it("can be disabled via options", () => {
    const { context, stats } = applyUniversalTokenControl(
      { issueId: "ISS-1", raw: "x".repeat(500) },
      { enabled: false },
    );
    expect(stats.enabled).toBe(false);
    expect(stats.savedPercent).toBe(0);
    expect(context.geetorusTokenControlDirective).toBeUndefined();
  });
});
