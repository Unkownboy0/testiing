import { describe, expect, it } from "vitest";
import { PONYTAIL_RULES, ponytailRulesFor, RTK_RULES, rtkRulesFor } from "@geetorusai/goe";

describe("hidden token-saver rules", () => {
  it("adds Ponytail only to fresh sessions unless disabled", () => {
    expect(ponytailRulesFor(true)).toBe(PONYTAIL_RULES);
    expect(ponytailRulesFor(false)).toBe("");
    expect(ponytailRulesFor(true, { GEETORUS_PONYTAIL: "off" })).toBe("");
  });

  it("adds RTK only to fresh sessions when rtk is installed and not disabled", () => {
    expect(rtkRulesFor(true, true)).toBe(RTK_RULES);
    expect(rtkRulesFor(true, false)).toBe("");
    expect(rtkRulesFor(false, true)).toBe("");
    expect(rtkRulesFor(true, true, { GEETORUS_RTK: "off" })).toBe("");
  });
});
