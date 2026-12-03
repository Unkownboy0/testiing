export function readRunTokenCount(usage: Record<string, unknown> | null, ...keys: string[]): number | null {
  for (const key of keys) {
    const value = usage?.[key];
    if (typeof value === "number" && Number.isSafeInteger(value) && value >= 0) return value;
  }
  return null;
}
