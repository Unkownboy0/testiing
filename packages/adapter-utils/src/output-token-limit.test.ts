import { expect, it } from "vitest";
import { applyHostOutputTokenLimit } from "./server-utils.js";

it("applies the lower positive limit and preserves unconfigured behavior", () => {
  expect(applyHostOutputTokenLimit(2048, "512")).toBe(512);
  expect(applyHostOutputTokenLimit(128, "512")).toBe(128);
  expect(applyHostOutputTokenLimit(-1, "512")).toBe(512);
  expect(applyHostOutputTokenLimit(undefined, "512")).toBe(512);
  expect(applyHostOutputTokenLimit(-1, undefined)).toBe(-1);
  expect(() => applyHostOutputTokenLimit(2048, "1.5")).toThrow("positive integer");
});
