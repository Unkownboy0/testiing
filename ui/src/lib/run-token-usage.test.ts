import { expect, it } from "vitest";
import { readRunTokenCount } from "./run-token-usage";

it("distinguishes reported zero from missing and invalid counts", () => {
  expect(readRunTokenCount(null, "inputTokens")).toBeNull();
  expect(readRunTokenCount({ inputTokens: 0 }, "inputTokens")).toBe(0);
  expect(readRunTokenCount({ inputTokens: -1, prompt_tokens: 42 }, "inputTokens", "prompt_tokens")).toBe(42);
  expect(readRunTokenCount({ inputTokens: "0" }, "inputTokens")).toBeNull();
});
