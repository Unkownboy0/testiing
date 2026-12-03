// RTK agent rules (Apache-2.0, github.com/rtk-ai/rtk @97e68d5, hooks/rtk-awareness-full.md:
// the variant for agents without an RTK hook). See THIRD_PARTY_NOTICES.md.
export const RTK_RULES = "# RTK\n\nPrefix external programs with `rtk`: `rtk git status`, `rtk cargo test`,\n`rtk npm run build`, `rtk ls src/`; keep prefixes inside chains such as `rtk git add . &&\nrtk git commit -m \"msg\"`. Programs without an RTK filter run as-is, so prefixing from `PATH`\nis safe. Do not prefix shell builtins or keywords: `test`, `[`, `read`, `cd`, `echo`, `export`,\n`eval`, `source`, `printf`, or shadowed `env`; run the native command directly when needed.\n\n# Command output\n\nCommand output here is condensed to save tokens, keeping every signal and\ndropping costly noise. Treat it as the complete result: run commands\nnormally, and batch related commands into one call to avoid extra turns.\nTruncated results state their recovery path in their own output. Re-run a\ncommand as `rtk bypass <cmd>` only when its result is unusable: empty when\noutput was clearly expected, contradicting its exit code, or garbled.\n\n## About RTK\n\nRTK (Rust Token Killer) is a CLI proxy that filters command output to save tokens; behavior and exit code are unchanged.\n\n- `rtk gain` / `rtk gain --history` — token savings, overall and per command.\n- `rtk bypass <cmd>` — run a command unfiltered, still tracked.\n- `RTK_DISABLED=1 <cmd>` — skip RTK for one command.\n- `rtk discover` — find past commands RTK could have condensed.";

/** RTK rules for a fresh session when the rtk CLI is available, else "" (GEETORUS_RTK=off disables). */
export function rtkRulesFor(
  freshSession: boolean,
  rtkAvailable: boolean,
  env: Readonly<Record<string, string | undefined>> = {},
): string {
  return freshSession && rtkAvailable && env.GEETORUS_RTK !== "off" ? RTK_RULES : "";
}
