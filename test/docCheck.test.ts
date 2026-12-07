import { spawnSync } from "node:child_process";
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { afterEach, expect, it } from "vitest";

const script = join(process.cwd(), "templates/project/scripts/check_docs.py");
const roots: string[] = [];
afterEach(() => { for (const root of roots.splice(0)) rmSync(root, { recursive: true, force: true }); });

const lines = (n: number, text = "x") => `${text}\n`.repeat(n);
const rules = (log = "BUILD_LOG_I.md") => `Active log: docs/${log}\n`;

function project(files: Record<string, string>) {
  const root = mkdtempSync(join(tmpdir(), "doc-check-"));
  roots.push(root);
  write(root, files);
  return root;
}

function write(root: string, files: Record<string, string>) {
  for (const [name, text] of Object.entries(files)) {
    mkdirSync(join(root, name, ".."), { recursive: true });
    writeFileSync(join(root, name), text);
  }
}

const check = (root: string, ...args: string[]) =>
  spawnSync("python3", [script, "--root", root, ...args], { encoding: "utf8" });

const git = (root: string, ...args: string[]) =>
  spawnSync("git", ["-c", "user.name=Test", "-c", "user.email=test@example.invalid", ...args],
    { cwd: root, encoding: "utf8" });

it("passes a short roadmap and context and a log under its cap", () => {
  const root = project({
    ".clinerules": rules(), "docs/ROADMAP.md": rules() + lines(100),
    ".context.md": lines(150), "docs/BUILD_LOG_I.md": lines(1500),
  });
  const result = check(root);
  expect(result.status).toBe(0);
  expect(result.stdout).toContain("Active build log: docs/BUILD_LOG_I.md (1500/1500 lines)");
});

it("fails without a build log", () => {
  const result = check(project({ "docs/ROADMAP.md": lines(5) }));
  expect(result.status).toBe(1);
  expect(result.stdout).toContain("no build log");
});

it("fails a log over the cap and warns on a long roadmap", () => {
  const root = project({
    ".clinerules": rules(), "docs/ROADMAP.md": rules() + lines(160),
    "docs/BUILD_LOG_I.md": lines(1501),
  });
  const result = check(root);
  expect(result.status).toBe(1);
  expect(result.stdout).toContain("FAIL  docs/BUILD_LOG_I.md: 1501 lines (cap 1500)");
  expect(result.stdout).toContain("WARN  docs/ROADMAP.md: 161 lines (target 150)");
});

it("fails an overgrown roadmap or context", () => {
  const root = project({
    ".clinerules": rules(), "docs/ROADMAP.md": rules() + lines(200),
    ".context.md": lines(251), "docs/BUILD_LOG_I.md": lines(1),
  });
  const result = check(root);
  expect(result.status).toBe(1);
  expect(result.stdout).toContain("FAIL  docs/ROADMAP.md: 201 lines (cap 200)");
  expect(result.stdout).toContain("FAIL  .context.md: 251 lines (cap 250)");
});

it("orders numerals and requires pointers to name the active log", () => {
  const root = project({
    ".clinerules": rules("APP_BUILD_LOG_IX.md"), "docs/ROADMAP.md": rules("APP_BUILD_LOG_IV.md"),
    "docs/APP_BUILD_LOG_IV.md": lines(1), "docs/APP_BUILD_LOG_IX.md": lines(1),
  });
  const result = check(root);
  expect(result.status).toBe(1);
  expect(result.stdout).toContain("Active build log: docs/APP_BUILD_LOG_IX.md");
  expect(result.stdout).toContain("FAIL  docs/ROADMAP.md does not name the active log APP_BUILD_LOG_IX.md");
  expect(result.stdout).not.toContain(".clinerules does not name");
});

it("requires a log entry in the change since the base", () => {
  const root = project({ ".clinerules": rules(), "docs/BUILD_LOG_I.md": lines(1, "# Build log I") });
  git(root, "init", "-q", "-b", "main");
  git(root, "add", ".");
  git(root, "commit", "-qm", "base");
  git(root, "switch", "-qc", "task");
  write(root, { "src/app.ts": lines(3) });
  git(root, "add", ".");
  git(root, "commit", "-qm", "change without entry");
  const missing = check(root, "--require-log-change", "main");
  expect(missing.status).toBe(1);
  expect(missing.stdout).toContain("FAIL  docs/BUILD_LOG_I.md has no entry for this change");

  write(root, { "docs/BUILD_LOG_I.md": "# Build log I\n\n## 2026-12-06 - Change\n" });
  git(root, "commit", "-qam", "log entry");
  expect(check(root, "--require-log-change", "main").status).toBe(0);
  expect(check(root, "--require-log-change", "no-such-ref").stdout).toContain("cannot compare");
});
