#!/usr/bin/env node

const { execSync } = require("child_process");
const path = require("path");
const fs = require("fs");
const os = require("os");

const REPO_URL = "https://github.com/flitzrrr/frontend-design-skills.git";
const SKILL_DIR = path.join(os.homedir(), ".frontend-design-skills");

const PLATFORMS = {
  "claude-code": {
    name: "Claude Code",
    dir: null,
    note: "Clone repo into your project. CLAUDE.md will be auto-discovered.",
  },
  cursor: {
    name: "Cursor",
    dir: null,
    note: "Clone repo into your workspace. .cursorrules will be auto-loaded.",
  },
  windsurf: {
    name: "Windsurf",
    dir: null,
    note: "Clone repo into your workspace. .windsurfrules will be auto-loaded.",
  },
  lovable: {
    name: "Lovable",
    dir: null,
    note: "Clone repo into your workspace. .lovable will be auto-loaded.",
  },
  codex: {
    name: "Codex (OpenAI)",
    dir: path.join(os.homedir(), ".codex", "skills"),
  },
  copilot: {
    name: "VS Code (GitHub Copilot)",
    dir: path.join(os.homedir(), ".copilot", "skills"),
  },
  antigravity: {
    name: "Antigravity (Gemini)",
    dir: path.join(os.homedir(), ".gemini", "antigravity", "skills"),
  },
  opencode: {
    name: "OpenCode",
    dir: path.join(os.homedir(), ".config", "opencode", "skills"),
  },
  aider: {
    name: "Aider",
    dir: null,
    note: "Clone repo into your workspace. .aider/conventions.md in output/ can be copied.",
  },
};

function log(msg) {
  console.log(`  ${msg}`);
}

function header(msg) {
  console.log(`\n> ${msg}\n`);
}

function cloneRepo() {
  if (fs.existsSync(SKILL_DIR)) {
    log("Updating existing installation...");
    try {
      execSync("git pull --ff-only", { cwd: SKILL_DIR, stdio: "pipe" });
      log("Updated to latest version.");
    } catch {
      log("Warning: Could not update. Using existing version.");
    }
  } else {
    log(`Cloning ${REPO_URL}...`);
    execSync(`git clone --depth 1 ${REPO_URL} "${SKILL_DIR}"`, {
      stdio: "pipe",
    });
    log("Cloned successfully.");
  }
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

  if (!config.dir) {
    log(config.note);
    return;
  }

  cloneRepo();

  const skillsSrc = path.join(SKILL_DIR, "skills-src");
  if (!fs.existsSync(skillsSrc)) {
    console.error("Error: skills-src/ not found in cloned repo.");
    process.exit(1);
  }

  fs.mkdirSync(config.dir, { recursive: true });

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
    const dst = path.join(config.dir, skill);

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

  log(`Linked ${linked} skills to ${config.dir}`);
}

function installAll() {
  header("Frontend Design Skills — Installing for all platforms");
  cloneRepo();

  for (const [platform, config] of Object.entries(PLATFORMS)) {
    if (config.dir) {
      installPlatform(platform);
    } else {
      log(`[${config.name}] ${config.note}`);
    }
  }
}

function listSkills() {
  header("Frontend Design Skills — 21 Skills");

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

  log(`\n  Total: 21 skills from 12 sources`);
}

function update() {
  header("Updating Frontend Design Skills");
  if (!fs.existsSync(SKILL_DIR)) {
    log("Not installed yet. Run 'install' first.");
    process.exit(1);
  }
  cloneRepo();
  log("Done. Run 'install' again to re-link if needed.");
}

function showUsage() {
  console.log(`
  Frontend Design Skills — 21 web design skills for AI coding tools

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
