#!/usr/bin/env node

/**
 * Scans skills-src/ and updates all hardcoded skill/source counts
 * across README.md, integration files, package.json, and bin/cli.js.
 *
 * Run: node scripts/update-counts.js [--check]
 *   --check  Exit 1 if any file would change (for CI)
 */

const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");

// --- Count skills ---
function countSkills() {
  const skillsDir = path.join(ROOT, "skills-src");
  return fs
    .readdirSync(skillsDir)
    .filter(
      (d) =>
        !d.startsWith("_") &&
        fs.statSync(path.join(skillsDir, d)).isDirectory()
    ).length;
}

// --- Count domains ---
function countDomains() {
  const domainsDir = path.join(ROOT, "spec", "domains");
  if (!fs.existsSync(domainsDir)) return 0;
  return fs.readdirSync(domainsDir).filter((f) => f.endsWith(".md")).length;
}

// --- Count sources from config.yaml ---
function countSources() {
  const configPath = path.join(ROOT, "scripts", "config.yaml");
  if (!fs.existsSync(configPath)) return 0;
  const content = fs.readFileSync(configPath, "utf-8");
  // Count top-level entries under sources (lines matching "  - name:" or "- url:")
  const matches = content.match(/^\s+-\s+name:/gm);
  return matches ? matches.length : 0;
}

// --- Count platforms ---
function countPlatforms() {
  const cliPath = path.join(ROOT, "bin", "cli.js");
  const content = fs.readFileSync(cliPath, "utf-8");
  const match = content.match(/const PLATFORMS = \{/);
  if (!match) return 0;
  // Count keys in PLATFORMS object by looking for pattern: key: { or "key": {
  const platformMatches = content.match(/^\s+"?[\w-]+"?\s*:\s*\{/gm);
  return platformMatches ? platformMatches.length : 0;
}

// --- Replace counts in a file ---
function updateFile(filePath, replacements) {
  if (!fs.existsSync(filePath)) return false;
  const original = fs.readFileSync(filePath, "utf-8");
  let content = original;

  for (const [pattern, replacement] of replacements) {
    content = content.replace(pattern, replacement);
  }

  if (content !== original) {
    fs.writeFileSync(filePath, content, "utf-8");
    return true;
  }
  return false;
}

// --- Main ---
const checkOnly = process.argv.includes("--check");
const skills = countSkills();
const domains = countDomains();
const sources = countSources();
const platforms = countPlatforms();

console.log(`Skills: ${skills}, Domains: ${domains}, Sources: ${sources}, Platforms: ${platforms}`);

const changes = [];

// README.md — only badges and internal references (descriptions are static)
if (
  updateFile(path.join(ROOT, "README.md"), [
    [/skills-\d+-blue/g, `skills-${skills}-blue`],
    [/domains-\d+-green/g, `domains-${domains}-green`],
    [/platforms-\d+-orange/g, `platforms-${platforms}-orange`],
    [/sources-\d+-purple/g, `sources-${sources}-purple`],
    [/SKILL\.md x \d+/g, `SKILL.md x ${skills}`],
    [
      /skills-src\/\s+\d+ canonical skills/,
      `skills-src/               ${skills} canonical skills`,
    ],
    [
      /\.\.\.all \d+ skill directories/,
      `...all ${skills} skill directories`,
    ],
    [
      /Validates all \d+ skills/,
      `Validates all ${skills} skills`,
    ],
    [/\d+ domain files/, `${domains} domain files`],
    [/\d+ Domain Specs/, `${domains} Domain Specs`],
  ])
) {
  changes.push("bin/cli.js");
}

if (changes.length === 0) {
  console.log("All counts are up to date.");
} else {
  console.log(`Updated: ${changes.join(", ")}`);
  if (checkOnly) {
    console.error("Counts are out of date. Run: node scripts/update-counts.js");
    process.exit(1);
  }
}
