#!/usr/bin/env node

const { execSync } = require("child_process");
const path = require("path");
const fs = require("fs");
const os = require("os");

const REPO_URL = "https://github.com/flitzrrr/frontend-design-skills.git";
const SKILL_DIR = path.join(os.homedir(), ".frontend-design-skills");

// Resolve the package root (where skills-src/ and integration files live)
const PKG_ROOT = path.resolve(__dirname, "..");

const PLATFORMS = {
  "claude-code": {
    name: "Claude Code",
    type: "project",
    files: ["CLAUDE.md"],
  },
  cursor: {
    name: "Cursor",
    type: "project",
    files: [".cursorrules"],
  },
  windsurf: {
    name: "Windsurf",
    type: "project",
    files: [".windsurfrules"],
  },
  lovable: {
    name: "Lovable",
    type: "project",
    files: [".lovable"],
  },
  codex: {
    name: "Codex (OpenAI)",
    type: "global",
    dir: path.join(os.homedir(), ".codex", "skills"),
    files: ["AGENTS.md"],
  },
  copilot: {
    name: "VS Code (GitHub Copilot)",
    type: "global",
    dir: path.join(os.homedir(), ".copilot", "skills"),
  },
  antigravity: {
    name: "Antigravity (Gemini)",
    type: "global",
    dir: path.join(os.homedir(), ".gemini", "antigravity", "skills"),
  },
  opencode: {
    name: "OpenCode",
    type: "global",
    dir: path.join(os.homedir(), ".config", "opencode", "skills"),
  },
  aider: {
    name: "Aider",
    type: "project",
    files: [".aider/conventions.md"],
  },
};

function log(msg) {
  console.log(`  ${msg}`);
}

function header(msg) {
  console.log(`\n> ${msg}\n`);
}

function ensureSkillCache() {
  if (fs.existsSync(SKILL_DIR)) {
    log("Updating skill cache...");
    try {
      execSync("git pull --ff-only", { cwd: SKILL_DIR, stdio: "pipe" });
      log("Updated to latest version.");
    } catch {
      log("Warning: Could not update. Using existing cache.");
    }
  } else {
    log(`Cloning ${REPO_URL}...`);
    execSync(`git clone --depth 1 ${REPO_URL} "${SKILL_DIR}"`, {
      stdio: "pipe",
    });
    log("Cloned successfully.");
  }
}

// Resolve skills-src from npm package (preferred) or git cache (fallback)
function resolveSkillsSrc() {
  const pkgSkills = path.join(PKG_ROOT, "skills-src");
  if (fs.existsSync(pkgSkills)) return pkgSkills;
  const cacheSkills = path.join(SKILL_DIR, "skills-src");
  if (fs.existsSync(cacheSkills)) return cacheSkills;
  return null;
}

function copyFile(src, dst) {
  const dstDir = path.dirname(dst);
  fs.mkdirSync(dstDir, { recursive: true });
  fs.copyFileSync(src, dst);
}

function linkSkillsTo(targetDir, skillsSrc) {
  fs.mkdirSync(targetDir, { recursive: true });

  const skills = fs
    .readdirSync(skillsSrc)
    .filter(
      (d) =>
        !d.startsWith("_") &&
        fs.statSync(path.join(skillsSrc, d)).isDirectory()
    );

  let linked = 0;
  for (const skill of skills) {
    const src = path.join(skillsSrc, skill);
    const dst = path.join(targetDir, skill);

    if (fs.existsSync(dst)) {
      try {
        fs.rmSync(dst, { recursive: true });
      } catch {
        /* ignore */
      }
    }

    try {
      fs.symlinkSync(src, dst, "junction");
      linked++;
    } catch {
      log(`Warning: Could not symlink ${skill}`);
    }
  }

  return linked;
}

function installPlatform(platform) {
  const config = PLATFORMS[platform];
  if (!config) {
    console.error(
      `Unknown platform: ${platform}\nAvailable: ${Object.keys(PLATFORMS).join(", ")}`
    );
    process.exit(1);
  }

  header(`Installing for ${config.name}`);

  const skillsSrc = resolveSkillsSrc();
  if (!skillsSrc) {
    ensureSkillCache();
  }
  const finalSkillsSrc = skillsSrc || path.join(SKILL_DIR, "skills-src");

  if (!fs.existsSync(finalSkillsSrc)) {
    console.error("Error: skills-src/ not found.");
    process.exit(1);
  }

  if (config.type === "project") {
    // Project-level: copy integration files + symlink skills-src into cwd
    const cwd = process.cwd();

    // Copy integration files
    if (config.files) {
      for (const file of config.files) {
        const src = path.join(PKG_ROOT, file);
        const dst = path.join(cwd, file);
        if (fs.existsSync(src)) {
          copyFile(src, dst);
          log(`Copied ${file}`);
        }
      }
    }

    // Symlink skills-src into project
    const dst = path.join(cwd, "skills-src");
    if (!fs.existsSync(dst)) {
      try {
        fs.symlinkSync(finalSkillsSrc, dst, "junction");
        log(`Linked skills-src/ → ${finalSkillsSrc}`);
      } catch {
        log("Warning: Could not symlink skills-src/. Copy manually if needed.");
      }
    } else {
      log("skills-src/ already exists in project.");
    }
  } else {
    // Global: symlink individual skills into global dir
    if (!skillsSrc) ensureSkillCache();
    const linked = linkSkillsTo(config.dir, finalSkillsSrc);
    log(`Linked ${linked} skills to ${config.dir}`);

    // Copy project-level integration files if specified
    if (config.files) {
      const cwd = process.cwd();
      for (const file of config.files) {
        const src = path.join(PKG_ROOT, file);
        const dst = path.join(cwd, file);
        if (fs.existsSync(src)) {
          copyFile(src, dst);
          log(`Copied ${file} to project`);
        }
      }
    }
  }
}

function installAll() {
  header("Frontend Design Skills — Installing for all detected platforms");

  const skillsSrc = resolveSkillsSrc();
  if (!skillsSrc) ensureSkillCache();

  for (const [platform] of Object.entries(PLATFORMS)) {
    installPlatform(platform);
  }
}

function countSkills() {
  const skillsDir = path.join(PKG_ROOT, "skills-src");
  if (!fs.existsSync(skillsDir)) return 0;
  return fs.readdirSync(skillsDir).filter(d => !d.startsWith("_") && fs.statSync(path.join(skillsDir, d)).isDirectory()).length;
}

function listSkills() {
  header(`Frontend Design Skills — ${countSkills()} Skills`);

  const categories = {
    Meta: ["webdesign-review"],
    "Core Design": ["ui-design", "ux-design"],
    Detail: ["web-typography", "color-theory", "accessibility"],
    Implementation: [
      "usability",
      "responsive-design",
      "navigation-design",
      "images-media",
      "branding-identity",
    ],
    Strategy: [
      "customer-journey",
      "design-process",
      "ai-design-workflow",
      "landing-pages",
      "website-audit",
    ],
    "Trends & Patterns": [
      "design-trends",
      "ui-patterns",
      "visual-direction",
      "component-patterns",
      "agent-ui-design",
    ],
  };

  for (const [category, skills] of Object.entries(categories)) {
    log(`\n  ${category}:`);
    for (const skill of skills) {
      log(`    - ${skill}`);
    }
  }

  log(`\n  Total: ${countSkills()} skills`);
}

function update() {
  header("Updating Frontend Design Skills");
  if (!fs.existsSync(SKILL_DIR)) {
    log("Not installed yet. Run 'install' first.");
    process.exit(1);
  }
  ensureSkillCache();
  log("Done. Run 'install' again to re-link if needed.");
}

function showUsage() {
  console.log(`
  Frontend Design Skills — web design skills for AI coding tools

  Usage:
    npx @flitzrrr/frontend-design-skills <command> [platform]

  Commands:
    install              Install for all detected platforms
    install <platform>   Install for a specific platform
    update               Pull latest skills
    list                 List all available skills

  Platforms:
    ${Object.entries(PLATFORMS)
      .map(([k, v]) => `${k.padEnd(16)} ${v.name}`)
      .join("\n    ")}

  Examples:
    npx @flitzrrr/frontend-design-skills install
    npx @flitzrrr/frontend-design-skills install codex
    npx @flitzrrr/frontend-design-skills list
`);
}

// Main
const args = process.argv.slice(2);
const command = args[0];

switch (command) {
  case "install":
    if (args[1]) {
      installPlatform(args[1]);
    } else {
      installAll();
    }
    break;
  case "update":
    update();
    break;
  case "list":
    listSkills();
    break;
  default:
    showUsage();
    break;
}
