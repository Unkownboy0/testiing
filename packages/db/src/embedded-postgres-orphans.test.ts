import { describe, expect, it } from "vitest";
import { isStaleEmbeddedPostgresLock, selectOrphanedEmbeddedPostgres } from "./embedded-postgres-orphans.js";

const EMBEDDED =
  '"D:/app/node_modules/.pnpm/@embedded-postgres+windows-x64@18/node_modules/@embedded-postgres/windows-x64/native/bin/postgres.exe"';

describe("embedded postgres orphan recovery", () => {
  it("recognises the stale shared-memory / lock symptoms", () => {
    expect(isStaleEmbeddedPostgresLock(["FATAL:  pre-existing shared memory block is still in use"])).toBe(true);
    expect(isStaleEmbeddedPostgresLock([], new Error('lock file "postmaster.pid" already exists'))).toBe(true);
    expect(isStaleEmbeddedPostgresLock(["FATAL: password authentication failed"])).toBe(false);
  });

  it("selects only embedded-postgres processes whose parent is gone", () => {
    const alive = new Set([100, 200]);
    const picked = selectOrphanedEmbeddedPostgres(
      [
        { pid: 1, ppid: 999, commandLine: `${EMBEDDED} --forkchild="io_worker" 6044` }, // parent dead
        { pid: 2, ppid: 100, commandLine: `${EMBEDDED} -D data` }, // live parent (running server)
        { pid: 3, ppid: 1, commandLine: `/usr/lib/embedded-postgres/bin/postgres -D x` }, // reparented to init
        { pid: 4, ppid: 999, commandLine: "C:/Program Files/PostgreSQL/16/bin/postgres.exe" }, // system install
        { pid: 5, ppid: 200, commandLine: `${EMBEDDED} --forkchild="io_worker"` }, // live parent
      ],
      (pid) => alive.has(pid),
    );
    expect(picked.map((p) => p.pid)).toEqual([1, 3]);
  });
});
