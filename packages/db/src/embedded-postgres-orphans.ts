// Recovery for embedded PostgreSQL processes left behind when Geetorus is killed hard
// (taskkill /T, crash, reboot of the parent shell). The postmaster's workers outlive it
// and keep the shared-memory block, so every later start fails with "pre-existing shared
// memory block is still in use". We stop only embedded-postgres processes whose parent
// process is gone, then the caller retries the start once.
import { execFile } from "node:child_process";

export interface PostgresProcessInfo {
  pid: number;
  ppid: number;
  commandLine: string;
}

/** True when a start failure is the stale-lock / shared-memory symptom of orphans. */
export function isStaleEmbeddedPostgresLock(recentLogs: string[], error?: unknown): boolean {
  const haystack = [...recentLogs, error instanceof Error ? error.message : String(error ?? "")]
    .join("\n")
    .toLowerCase();
  return (
    haystack.includes("shared memory block") ||
    haystack.includes("could not attach to shared memory") ||
    haystack.includes('lock file "postmaster.pid" already exists') ||
    haystack.includes("is another postmaster already running")
  );
}

function isAlive(pid: number): boolean {
  if (!Number.isInteger(pid) || pid <= 1) return false;
  try {
    process.kill(pid, 0);
    return true;
  } catch (err) {
    // EPERM: exists but owned by someone else.
    return (err as NodeJS.ErrnoException).code === "EPERM";
  }
}

/**
 * Orphans: embedded-postgres processes (by binary path) whose parent is gone. On POSIX an
 * orphan is re-parented to init (ppid 1). A system PostgreSQL never matches the path filter.
 */
export function selectOrphanedEmbeddedPostgres(
  processes: PostgresProcessInfo[],
  isProcessAlive: (pid: number) => boolean = isAlive,
): PostgresProcessInfo[] {
  return processes.filter(
    (p) =>
      /[\\/]@?embedded-postgres[\\/]/i.test(p.commandLine) &&
      p.pid !== process.pid &&
      (p.ppid <= 1 || !isProcessAlive(p.ppid)),
  );
}

function listPostgresProcesses(): Promise<PostgresProcessInfo[]> {
  return new Promise((resolve) => {
    if (process.platform === "win32") {
      const script =
        "Get-CimInstance Win32_Process -Filter \"Name='postgres.exe'\" | " +
        "Select-Object ProcessId,ParentProcessId,CommandLine | ConvertTo-Json -Compress";
      execFile(
        "powershell.exe",
        ["-NoProfile", "-NonInteractive", "-Command", script],
        { windowsHide: true, timeout: 20_000 },
        (err, stdout) => {
          if (err || !stdout.trim()) return resolve([]);
          try {
            const parsed = JSON.parse(stdout) as unknown;
            const rows = (Array.isArray(parsed) ? parsed : [parsed]) as Array<Record<string, unknown>>;
            resolve(
              rows.map((r) => ({
                pid: Number(r.ProcessId),
                ppid: Number(r.ParentProcessId),
                commandLine: String(r.CommandLine ?? ""),
              })),
            );
          } catch {
            resolve([]);
          }
        },
      );
      return;
    }
    execFile("ps", ["-eo", "pid=,ppid=,args="], { timeout: 20_000 }, (err, stdout) => {
      if (err) return resolve([]);
      resolve(
        stdout
          .split("\n")
          .map((line) => line.trim().match(/^(\d+)\s+(\d+)\s+(.*)$/))
          .filter((m): m is RegExpMatchArray => m !== null && /postgres/.test(m[3]))
          .map((m) => ({ pid: Number(m[1]), ppid: Number(m[2]), commandLine: m[3] })),
      );
    });
  });
}

/** Stop orphaned embedded-postgres processes; returns the pids that were signalled. */
export async function reapOrphanedEmbeddedPostgres(
  log: (message: string) => void = () => {},
): Promise<number[]> {
  const orphans = selectOrphanedEmbeddedPostgres(await listPostgresProcesses());
  const reaped: number[] = [];
  for (const orphan of orphans) {
    try {
      process.kill(orphan.pid, "SIGKILL");
      reaped.push(orphan.pid);
    } catch (err) {
      log(`Could not stop orphaned embedded PostgreSQL pid ${orphan.pid}: ${(err as Error).message}`);
    }
  }
  if (reaped.length > 0) {
    log(`Stopped ${reaped.length} orphaned embedded PostgreSQL process(es): ${reaped.join(", ")}`);
    // Give Windows a moment to release the shared-memory section.
    await new Promise((r) => setTimeout(r, 1500));
  }
  return reaped;
}
