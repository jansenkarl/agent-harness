import { spawnSync } from "node:child_process";
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { afterEach, expect, it } from "vitest";

const script = join(process.cwd(), "templates/project/scripts/check_file_sizes.py");
const roots: string[] = [];
afterEach(() => { for (const root of roots.splice(0)) rmSync(root, { recursive: true, force: true }); });

function project(files: Record<string, number>) {
  const root = mkdtempSync(join(tmpdir(), "size-check-"));
  roots.push(root);
  for (const [name, lines] of Object.entries(files)) {
    mkdirSync(join(root, name, ".."), { recursive: true });
    writeFileSync(join(root, name), "x\n".repeat(lines));
  }
  return (...args: string[]) => spawnSync("python3", [script, "--root", root, ...args], { encoding: "utf8" });
}

it("passes within limits and warns over the target without failing", () => {
  const result = project({ "src/Small.swift": 10, "src/Mid.ts": 320 })();
  expect(result.status).toBe(0);
  expect(result.stdout).toContain("WARN  src/Mid.ts: 320 lines");
  expect(result.stdout).toContain("Scanned 2 source files");
});

it("fails over the hard maximum", () => {
  const result = project({ "src/Big.py": 451 })();
  expect(result.status).toBe(1);
  expect(result.stdout).toContain("FAIL  src/Big.py: 451 lines");
});

it("skips documentation, dependency folders and unlisted extensions", () => {
  const check = project({ "docs/Long.md": 900, "node_modules/pkg/index.js": 900,
    "src/Big.swift": 500, "src/Ok.ts": 5 });
  expect(check().stdout).toContain("Scanned 2 source files");
  const onlyTs = check("--ext", ".ts");
  expect(onlyTs.status).toBe(0);
  expect(onlyTs.stdout).toContain("Scanned 1 source files");
});
