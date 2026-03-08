#!/usr/bin/env node

import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { existsSync } from "node:fs";
import { promises as fs } from "node:fs";
import { createRequire } from "node:module";
import path from "node:path";
import { fileURLToPath } from "node:url";

class CommandError extends Error {
  constructor(message, exitCode = 1) {
    super(message);
    this.name = "CommandError";
    this.exitCode = exitCode;
  }
}

const scriptDir = path.dirname(fileURLToPath(import.meta.url));
const rootDir = path.resolve(scriptDir, "..");
const requireFromRoot = createRequire(path.join(rootDir, "package.json"));

const hashFile = path.join(rootDir, "src/canvas-host/a2ui/.bundle.hash");
const outputFile = path.join(rootDir, "src/canvas-host/a2ui/a2ui.bundle.js");
const a2uiRendererDir = path.join(rootDir, "vendor/a2ui/renderers/lit");
const a2uiAppDir = path.join(rootDir, "apps/shared/OpenClawKit/Tools/CanvasA2UI");
const inputPaths = [
  path.join(rootDir, "package.json"),
  path.join(rootDir, "pnpm-lock.yaml"),
  a2uiRendererDir,
  a2uiAppDir,
];

function printFailureAndExit(error) {
  if (!(error instanceof CommandError)) {
    const message = error instanceof Error ? error.message : String(error);
    if (message) {
      console.error(message);
    }
  }
  console.error("A2UI bundling failed. Re-run with: pnpm canvas:a2ui:bundle");
  console.error("If this persists, verify pnpm deps and try again.");
  process.exit(error instanceof CommandError ? error.exitCode : 1);
}

function normalizePath(filePath) {
  return filePath.split(path.sep).join("/");
}

async function walk(entryPath, files) {
  const stats = await fs.stat(entryPath);
  if (stats.isDirectory()) {
    const entries = await fs.readdir(entryPath);
    for (const entry of entries) {
      await walk(path.join(entryPath, entry), files);
    }
    return;
  }
  files.push(entryPath);
}

async function computeHash() {
  const files = [];
  for (const inputPath of inputPaths) {
    await walk(inputPath, files);
  }
  files.sort((left, right) => normalizePath(left).localeCompare(normalizePath(right)));

  const hash = createHash("sha256");
  for (const filePath of files) {
    const relativePath = normalizePath(path.relative(rootDir, filePath));
    hash.update(relativePath);
    hash.update("\0");
    hash.update(await fs.readFile(filePath));
    hash.update("\0");
  }
  return hash.digest("hex");
}

function runCommand(command, args) {
  const result = spawnSync(command, args, {
    cwd: rootDir,
    env: process.env,
    shell: false,
    stdio: "inherit",
  });

  if (result.error) {
    throw result.error;
  }
  if (typeof result.status === "number" && result.status !== 0) {
    throw new CommandError(`${command} exited with status ${result.status}`, result.status);
  }
  if (result.signal) {
    throw new CommandError(`${command} terminated by signal ${result.signal}`);
  }
}

function resolveTypeScriptCli() {
  return requireFromRoot.resolve("typescript/bin/tsc");
}

function resolveRolldownCli() {
  try {
    const tsdownPackageJson = requireFromRoot.resolve("tsdown/package.json");
    const cliPath = path.resolve(path.dirname(tsdownPackageJson), "../rolldown/bin/cli.mjs");
    if (existsSync(cliPath)) {
      return cliPath;
    }
  } catch {
    // Fall through to the root install probe below.
  }

  try {
    const rootRolldownPackageJson = requireFromRoot.resolve("rolldown/package.json");
    const cliPath = path.resolve(path.dirname(rootRolldownPackageJson), "bin/cli.mjs");
    if (existsSync(cliPath)) {
      return cliPath;
    }
  } catch {
    // Fall through to the pnpm dlx fallback below.
  }

  return null;
}

function runPnpmDlx(args) {
  const result = spawnSync(`pnpm ${args.join(" ")}`, {
    cwd: rootDir,
    env: process.env,
    shell: true,
    stdio: "inherit",
  });

  if (result.error) {
    throw result.error;
  }
  if (typeof result.status === "number" && result.status !== 0) {
    throw new CommandError(`pnpm ${args.join(" ")} exited with status ${result.status}`, result.status);
  }
  if (result.signal) {
    throw new CommandError(`pnpm ${args.join(" ")} terminated by signal ${result.signal}`);
  }
}

async function main() {
  const hasSources = existsSync(a2uiRendererDir) && existsSync(a2uiAppDir);
  if (!hasSources) {
    if (existsSync(outputFile)) {
      console.log("A2UI sources missing; keeping prebuilt bundle.");
      return;
    }
    throw new CommandError(
      `A2UI sources missing and no prebuilt bundle found at: ${outputFile}`,
    );
  }

  const currentHash = await computeHash();
  if (existsSync(hashFile) && existsSync(outputFile)) {
    const previousHash = (await fs.readFile(hashFile, "utf8")).trim();
    if (previousHash === currentHash) {
      console.log("A2UI bundle up to date; skipping.");
      return;
    }
  }

  runCommand(process.execPath, [resolveTypeScriptCli(), "-p", path.join(a2uiRendererDir, "tsconfig.json")]);

  const rolldownCli = resolveRolldownCli();
  if (rolldownCli) {
    runCommand(process.execPath, [rolldownCli, "-c", path.join(a2uiAppDir, "rolldown.config.mjs")]);
  } else {
    runPnpmDlx(["-s", "dlx", "rolldown", "-c", path.join(a2uiAppDir, "rolldown.config.mjs")]);
  }

  await fs.writeFile(hashFile, `${currentHash}\n`);
}

main().catch(printFailureAndExit);
