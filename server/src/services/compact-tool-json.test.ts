import { describe, expect, it } from "vitest";
import { compactToolJson, compilePromptSections, readGoeOptions } from "@geetorusai/goe";

describe("compactToolJson", () => {
  it("honors the global bypass and independent overrides", () => {
    const text = " ".repeat(1024) + '{"a": 1}';
    const disabled = readGoeOptions({ GEETORUS_GOE_ENABLED: "false" });
    expect(compactToolJson(text, disabled)).toBe(text);
    expect(compilePromptSections(["a", "a"], "\n", disabled)).toBe("a\na");
    const jsonOnly = readGoeOptions({ GEETORUS_GOE_DEDUPLICATE_PROMPTS: "false" });
    expect(compactToolJson(text, jsonOnly)).toBe('{"a":1}');
    expect(compilePromptSections(["a", "a"], "\n", jsonOnly)).toBe("a\na");
  });
  it("preserves string escapes, large numeric literals, and duplicate keys", () => {
    const padding = " ".repeat(1024);
    const text = String.raw`{"id": 9007199254740993, "id": -0, "value": "two  words\n\"quoted\""}`;
    const expected = String.raw`{"id":9007199254740993,"id":-0,"value":"two  words\n\"quoted\""}`;
    expect(compactToolJson(padding + text)).toBe(expected);
  });

  it("passes small payloads, non-JSON output, and malformed JSON through verbatim", () => {
    const padding = " ".repeat(1024);
    for (const text of ['{ "a": 1 }', padding + "Error: tests failed", padding + '{"a":}']) {
      expect(compactToolJson(text)).toBe(text);
    }
  });
});
