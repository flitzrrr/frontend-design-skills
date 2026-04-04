#!/usr/bin/env node

/**
 * Basic tests for the frontend-design-skills CLI.
 */

const { execSync } = require("child_process");
const path = require("path");
const fs = require("fs");

const CLI = path.join(__dirname, "cli.js");
let passed = 0;
let failed = 0;

function test(name, fn) {
  try {
    fn();
    console.log(`  PASS  ${name}`);
    passed++;
  } catch (err) {
    console.log(`  FAIL  ${name}`);
    console.log(`        ${err.message}`);
    failed++;
  }
}

function assert(condition, msg) {
  if (!condition) throw new Error(msg || "Assertion failed");
}

function run(args = "") {
  return execSync(`"${process.execPath}" "${CLI}" ${args}`, { encoding: "utf-8", timeout: 10000 });
}

console.log("\n> Frontend Design Skills — CLI Tests\n");

// Test: no args shows usage
test("no args shows usage", () => {
  const out = run();
  assert(out.includes("Usage:"), "Should show usage");
  assert(out.includes("install"), "Should mention install command");
  assert(out.includes("frontend-design-skills"), "Should mention package name");
});

// Test: list command
test("list shows all 21 skills", () => {
  const out = run("list");
  assert(out.includes("21 Skills"), "Should show 21 skills");
  assert(out.includes("webdesign-review"), "Should list webdesign-review");
  assert(out.includes("ui-design"), "Should list ui-design");
  assert(out.includes("agent-ui-design"), "Should list agent-ui-design");
  assert(out.includes("Core Design"), "Should show Core Design category");
  assert(out.includes("Trends & Patterns"), "Should show Trends category");
});

// Test: unknown platform errors
test("unknown platform shows error", () => {
  try {
    run("install nonexistent-platform");
    assert(false, "Should have thrown");
  } catch (err) {
    assert(err.stderr.includes("Unknown platform") || err.status !== 0, "Should error on unknown platform");
  }
});

// Test: skills-src directory exists
test("skills-src/ has 21 skills", () => {
  const skillsDir = path.join(__dirname, "..", "skills-src");
  const skills = fs
    .readdirSync(skillsDir)
    .filter(
      (d) =>
        !d.startsWith("_") &&
        fs.statSync(path.join(skillsDir, d)).isDirectory() &&
        fs.existsSync(path.join(skillsDir, d, "SKILL.md"))
    );
  assert(skills.length === 21, `Expected 21 skills, got ${skills.length}`);
});

// Test: all integration files exist
test("integration files exist", () => {
  const root = path.join(__dirname, "..");
  const files = [
    "CLAUDE.md",
    "AGENTS.md",
    ".cursorrules",
    ".windsurfrules",
    ".lovable",
    ".github/copilot-instructions.md",
  ];
  for (const f of files) {
    assert(fs.existsSync(path.join(root, f)), `Missing: ${f}`);
  }
});

// Test: each SKILL.md has frontmatter
test("all SKILL.md files have name and description", () => {
  const skillsDir = path.join(__dirname, "..", "skills-src");
  const skills = fs
    .readdirSync(skillsDir)
    .filter(
      (d) =>
        !d.startsWith("_") &&
        fs.statSync(path.join(skillsDir, d)).isDirectory() &&
        fs.existsSync(path.join(skillsDir, d, "SKILL.md"))
    );
  for (const skill of skills) {
    const content = fs.readFileSync(
      path.join(skillsDir, skill, "SKILL.md"),
      "utf-8"
    );
    assert(content.startsWith("---"), `${skill}: Missing frontmatter`);
    assert(content.includes("name:"), `${skill}: Missing name field`);
    assert(content.includes("description:"), `${skill}: Missing description`);
  }
});

console.log(`\n  ${passed} passed, ${failed} failed\n`);
process.exit(failed > 0 ? 1 : 0);
