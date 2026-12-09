# Study Forge

[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](./LICENSE)
[![Agent Skills Standard](https://img.shields.io/badge/standard-agentskills.io-black.svg)](https://agentskills.io)
[![Python 3.9+ Zero-Deps](https://img.shields.io/badge/python-3.9%2B%20zero--deps-green.svg)](./scripts/state_manager.py)

A token-efficient, dual-track study engine for AI chat and coding agents. Pairs deep systems intuition and layman analogies with exam-writable theory, PYQ (Previous Year Question) tagging, active recall drills, and Base16-themed **Rapid (<= 7-8 pages)** or **Full** PDF notes (LaTeX/TikZ or HTML-to-PDF).

---

## Operating Modes

| Mode | Trigger / Purpose | Auxiliary Files Loaded |
| :--- | :--- | :--- |
| **Interactive Study** | Default unit-by-unit, single-chunk teaching with Growing Mindmaps & recall checks | None (runs from `SKILL.md`) |
| **Gamified Build** | Subject-matched interactive simulation/game framing | `references/gamification-patterns.md` |
| **Rapid-Fire Drill** | Timed acronym bursts, 2-mark definitions, and logged weak-spot checks | `.study-forge/<subject>/state.json` |
| **Note Compilation** | Publication-grade **Rapid Notes (<= 7-8p)** or **Full Notes** PDF/LaTeX/HTML | `references/pdf-and-latex-guide.md`, `references/themes-base16.md` |

---

## Architecture: Zero-Overhead & Minimal Footprint

Built on the open [Agent Skills specification](https://agentskills.io) — using the same progressive-disclosure philosophy popularized by token-conscious skills like [`JuliusBrussee/caveman`](https://github.com/JuliusBrussee/caveman):

1. **Discovery (~100 tokens):** Only `SKILL.md` frontmatter (`name`, `description`) loads passively at session start.
2. **Progressive Reference Loading:** `references/*.md` stays on disk until a user specifically activates gamified mode or PDF compilation.
3. **Compact State over Log Re-Reads:** CLI agents persist compact JSON summaries via `scripts/state_manager.py` (stdlib-only Python) instead of re-reading full conversation transcripts. Web chat agents emit a 4-line unit checkpoint block instead.

---

## Quick Install

### Option 1: Universal Skill CLI (`skills.sh`)

Works across 30+ coding agents (`claude-code`, `antigravity`, `gemini-cli`, `codex`, `cursor`, `opencode`, etc.):

```bash
# Global install (interactive or all detected agents)
npx skills add git404x/study-forge -g

# Or target a specific agent
npx skills add git404x/study-forge -g -a antigravity
npx skills add git404x/study-forge -g -a gemini-cli
npx skills add git404x/study-forge -g -a claude-code
```

### Option 2: Zero-Dependency Auto Installer (No Node.js Required)

Auto-detects installed agent paths on Linux/macOS (`~/.gemini/config/skills`, `~/.gemini/antigravity/skills`, `~/.gemini/skills`, `~/.claude/skills`, `~/.agents/skills`):

```bash
curl -fsSL https://raw.githubusercontent.com/git404x/study-forge/main/install.sh | bash
```

From a local clone:

```bash
git clone https://github.com/git404x/study-forge.git
cd study-forge

./install.sh                  # Auto-detect and install globally
./install.sh --project        # Install into ./.agents/skills/study-forge
./install.sh --agent claude   # Target: agy | antigravity | gemini | claude | agents | all
./install.sh --zip            # Build study-forge.zip for Claude.ai web upload
./install.sh --uninstall      # Remove installed copies
```

---

## Platform Setup Guide

### Antigravity (`agy` CLI & IDE)
- **Automated:** `npx skills add git404x/study-forge -g -a antigravity` or `./install.sh --agent agy`
- **Manual Global:** Copy `SKILL.md`, `references/`, `scripts/` into `~/.gemini/config/skills/study-forge/` (`agy` CLI) or `~/.gemini/antigravity/skills/study-forge/` (IDE).
- **Project-Scoped:** Place inside `<repo>/.agents/skills/study-forge/`.

### Gemini CLI
```bash
gemini skills install https://github.com/git404x/study-forge.git
```
Verify with `gemini skills list --all`.

### Gemini Web (Gems)
1. Open [gemini.google.com](https://gemini.google.com) -> **Gems** -> **New Gem**.
2. Name it **Study Forge**, paste the body of [`SKILL.md`](./SKILL.md) into **Instructions**.
3. Under **Knowledge**, upload [`references/gamification-patterns.md`](./references/gamification-patterns.md), [`references/pdf-and-latex-guide.md`](./references/pdf-and-latex-guide.md), and [`references/themes-base16.md`](./references/themes-base16.md).
4. Click **Save** and attach your syllabus PDF or paste unit topics.

### Claude Code
```text
/plugin marketplace add git404x/study-forge
/plugin install study-forge@study-forge
```
Or install directly as a personal skill: `npx skills add git404x/study-forge -g -a claude-code` (or copy into `~/.claude/skills/study-forge/`).

### Claude.ai (Web & Desktop)
Claude.ai requires a `.zip` containing a top-level `study-forge/` folder:
1. Run `./install.sh --zip` to generate `study-forge.zip`.
2. Open **Settings -> Customize -> Skills -> `+` -> Upload skill** and select `study-forge.zip`.

### Codex, Cursor & Other `agentskills.io` Agents
Copy into `~/.agents/skills/study-forge/` (global) or `<project>/.agents/skills/study-forge/` (workspace), or run `npx skills add git404x/study-forge`.

---

## Theme System & Credits

Study Forge binds all LaTeX (`tectonic`/`xelatex`/`pdflatex`), TikZ, SVG, and HTML-to-PDF rules strictly to 16 semantic tokens (`base00`–`base0F`) with **zero hardcoded layout colors**:

| Pair | Light Theme | Dark Theme | Attribution |
| :--- | :--- | :--- | :--- |
| **Ink** (Default) | `ink-classic` | `ink-oled` | Original by [`git404x`](https://github.com/git404x) (syntax accents inspired by Gruvbox Light) |
| **Gruvbox** | `gruvbox` | `gruvbox-dark` (OLED) | [Pavel Pertsev (`morhetz/gruvbox`)](https://github.com/morhetz/gruvbox) — MIT |
| **Catppuccin** | `catppuccin-latte` | `catppuccin-mocha` | [Catppuccin (`catppuccin/catppuccin`)](https://github.com/catppuccin/catppuccin) — MIT |
| **Nord** | `nord-light` | `nord` | [Arctic Ice Studio (`nordtheme/nord`)](https://github.com/nordtheme/nord) — MIT |
| **Tokyo Night** | `tokyo-night-light` | `tokyo-night` | [Enkia (`enkia/tokyo-night-vscode-theme`)](https://github.com/enkia/tokyo-night-vscode-theme) — MIT / [Folke (`folke/tokyonight.nvim`)](https://github.com/folke/tokyonight.nvim) — Apache-2.0 |
| **Rosé Pine** | `rose-pine-dawn` | `rose-pine` | [Rosé Pine (`rose-pine/rose-pine-theme`)](https://github.com/rose-pine/rose-pine-theme) — MIT |

Base16 semantic token architecture by [Chris Kempson (`chriskempson/base16`)](https://github.com/chriskempson/base16) — MIT.

---

## License & Attribution

Licensed under the **Apache License, Version 2.0** ([`LICENSE`](./LICENSE)).

You are free to use, modify, and share Study Forge openly. Under Apache-2.0 Section 4(d), redistributions and derivative works must preserve [`NOTICE`](./NOTICE), retaining attribution to:

- **Author:** [`github.com/git404x`](https://github.com/git404x) (`https://github.com/git404x/study-forge`)
- **Third-Party Color Schemes:** Upstream MIT / Apache-2.0 credits listed in [`NOTICE`](./NOTICE)
