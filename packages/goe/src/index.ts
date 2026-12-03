// Strip JSON formatting without reserializing values. Reserialization can
// round large numbers, discard duplicate keys, or alter string escapes.
const jsonStringOrWhitespace = /"(?:[^"\\]|\\.)*"|[ \t\r\n]+/g;

export function readGoeOptions(env: Readonly<Record<string, string | undefined>> = {}) {
  const enabled = env.GEETORUS_GOE_ENABLED !== "false";
  return {
    deduplicatePrompts: enabled && env.GEETORUS_GOE_DEDUPLICATE_PROMPTS !== "false",
    compactJson: enabled && env.GEETORUS_GOE_COMPACT_JSON !== "false",
  };
}

export function compilePromptSections(
  sections: Array<string | null | undefined>,
  separator = "\n\n",
  options = readGoeOptions(),
): string {
  const normalized = sections.map((section) => section?.trim() ?? "").filter(Boolean);
  return (options.deduplicatePrompts ? [...new Set(normalized)] : normalized).join(separator);
}

export function compactToolJson(text: string, options = readGoeOptions()): string {
  if (!options.compactJson || text.length < 1024 || !/^[ \t\r\n]*[\[{]/.test(text)) return text;
  try {
    JSON.parse(text);
    return text.replace(jsonStringOrWhitespace, (match) =>
      match.startsWith('"') ? match : "",
    );
  } catch {
    return text;
  }
}
export { PONYTAIL_RULES, ponytailRulesFor } from "./ponytail.js";
export { RTK_RULES, rtkRulesFor } from "./rtk.js";
