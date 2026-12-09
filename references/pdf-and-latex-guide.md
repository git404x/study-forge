# Study Forge: PDF, LaTeX, and Visual Rendering Guide

Load this reference ONLY when compiling **Rapid Notes (<= 7-8 pages)** or **Full Notes** into PDF, LaTeX, or Markdown deliverables.

## 1. Visual Design System (Dense Yet Breathable)

Every generated PDF must balance high information density with comfortable visual breathing room so long pre-exam reading never causes eye fatigue.

### Base16 Color Binding (`ink-classic` Default)

Never hardcode ad-hoc hex colors in layout rules. Always bind styling to the 16 `base00`–`base0F` semantic tokens defined in `references/themes-base16.md` (default: `ink-classic` on crisp `#FFFFFF` paper):

- **Page Background (`base00`):** `#FFFFFF` (`ink-classic` print default)
- **Elevated Surface (`base01`):** `#F6F6F5` (callout cards, code blocks, diagram fills)
- **Hairline & Stripe (`base02`):** `#E4E4E7` (borders, alternating table rows)
- **Muted Ink (`base03`) / Secondary (`base04`):** `#71717A` / `#52525B` (captions, footers, code comments)
- **Primary Body Ink (`base05`):** `#1C1C1E` (main body copy)
- **Headings (`base07` / `base06`):** `#09090B` / `#111113` (crisp black headings on light themes; light foreground on dark themes — never bright blue)
- **Semantic Accents (`base08`–`base0E`):** `#9D0006` (`base08` PYQ/traps), `#79740E` (`base0B` intuition/strings), `#076678` (`base0D` links/diagrams), `#8F3F71` (`base0E` keywords)

### Typography & Breathing Space

| Parameter | Rapid Notes (Max 7-8 Pages) | Full Notes (Master Compendium) |
| :--- | :--- | :--- |
| **Page Size & Margins** | A4, `0.48in` - `0.55in` margins | A4, `0.70in` - `0.80in` margins |
| **Body Font Size** | `8.5pt` - `9.2pt` (clean sans or crisp serif) | `10pt` - `10.5pt` |
| **Line Height** | `1.35` - `1.42` | `1.42` - `1.48` |
| **Paragraph Gap** | `4pt` - `5pt` | `7pt` - `9pt` |
| **Unit Pagination** | Compact flow; keep tables and diagrams unbroken | Dedicated new page per major Unit; move overflowing subsections intact |
| **Footer** | Page number only (`Page X of Y` or `X`) | Page number only (`Page X of Y` or `X`) |

### Clean Premium Glyphs (Zero Emojis)

Never insert emojis in PDFs or LaTeX files. Use these crisp glyphs:

| Meaning | Unicode (HTML / XeLaTeX / Tectonic) | LaTeX Safe Macro |
| :--- | :--- | :--- |
| PYQ / High-Yield | `★` (`[★ PYQ]`) | `\textsc{[$\star$ PYQ]}` |
| Core Concept | `◆` | `$\blacklozenge$` |
| Sub-step / Action | `▸` | `$\blacktriangleright$` |
| Completed / Verified | `✓` | `\checkmark` |
| Unit / Section | `§` | `\S` |
| Flow / Implies | `→` / `⇒` | `$\rightarrow$` / `$\Rightarrow$` |

### Distraction-Free Document Rule

- Never put AI meta-notes, source cross-check logs, merge policies, or "how to read this PDF" tutorials inside the PDF. Keep all meta-commentary in chat.
- Always expand acronyms in parentheses (`Full Form (ACR)` or `ACR (Full Form)`) so every section is self-contained for rapid scanning.
- Keep tables clean: alternating row shading (`base01`), crisp header bar (`base01` or `base02` with `base07` bold text, or inverted `base07` with `base00` text), never split mid-row across pages.

## 2. LaTeX + TikZ Toolchain

Use LaTeX when the user requests LaTeX notes, `.tex` source, math-heavy subjects (Automata, Maths, Algorithms, ML), or architecture-heavy technical compendiums.

### Compiler Preference

1. **Primary:** `tectonic document.tex` (zero-setup, self-contained, handles modern fonts and TikZ cleanly).
2. **Fallback (if `tectonic` unavailable):** `xelatex -interaction=nonstopmode document.tex` or `pdflatex -interaction=nonstopmode document.tex` (run twice for page totals).
3. **Markdown-to-PDF via LaTeX:** `pandoc notes.md -o notes.pdf --pdf-engine=tectonic`.

### Engine-Agnostic LaTeX Preamble (Compiles on Tectonic, XeLaTeX, and pdfLaTeX)

```latex
\documentclass[10pt,a4paper]{article}
\usepackage[a4paper,margin=0.72in]{geometry}
\usepackage{iftex}
\ifPDFTeX
  \usepackage[T1]{fontenc}
  \usepackage[utf8]{inputenc}
  \usepackage{lmodern}
\else
  \usepackage{fontspec}
\fi
\usepackage{microtype}
\usepackage{xcolor}
\usepackage{titlesec}
\usepackage{enumitem}
\usepackage{booktabs,tabularx,colortbl}
\usepackage{amsmath,amssymb}
\usepackage[most]{tcolorbox}
\usepackage{listings}
\usepackage{fancyhdr}
\usepackage{lastpage}
\usepackage{hyperref}
\usepackage{tikz}
\usetikzlibrary{arrows.meta,positioning,shapes.geometric,fit,backgrounds,calc}

% Base16 Semantic Palette (ink-classic default; swap block from themes-base16.md)
\definecolor{base00}{HTML}{FFFFFF}
\definecolor{base01}{HTML}{F6F6F5}
\definecolor{base02}{HTML}{E4E4E7}
\definecolor{base03}{HTML}{71717A}
\definecolor{base04}{HTML}{52525B}
\definecolor{base05}{HTML}{1C1C1E}
\definecolor{base06}{HTML}{111113}
\definecolor{base07}{HTML}{09090B}
\definecolor{base08}{HTML}{9D0006}
\definecolor{base09}{HTML}{AF3A03}
\definecolor{base0A}{HTML}{B57614}
\definecolor{base0B}{HTML}{79740E}
\definecolor{base0C}{HTML}{427B58}
\definecolor{base0D}{HTML}{076678}
\definecolor{base0E}{HTML}{8F3F71}
\definecolor{base0F}{HTML}{7C6F64}

\pagecolor{base00}
\color{base05}
\hypersetup{
  colorlinks=true, linkcolor=base0D, urlcolor=base0D,
  pdfcreator={Study Forge (github.com/git404x)}
}
\linespread{1.22}
\setlength{\parskip}{5pt}
\setlength{\parindent}{0pt}

% Page-number-only footer
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyfoot[C]{\small\color{base03}\thepage\ / \pageref{LastPage}}

% Clean section headings
\titleformat{\section}{\large\bfseries\color{base07}}{\S\thesection\ }{0pt}{}[\vspace{2pt}{\color{base02}\titlerule[0.6pt]}]
\titleformat{\subsection}{\normalsize\bfseries\color{base06}}{\thesubsection\ }{0pt}{}
\setlist{nosep, leftmargin=1.4em}

% Callout boxes
\newtcolorbox{intuitionbox}{
  colback=base01, colframe=base0B, boxrule=0pt, leftrule=2.5pt,
  arc=2pt, top=5pt, bottom=5pt, left=8pt, right=8pt, breakable
}
\newtcolorbox{pyqbox}{
  colback=base08!6!base00, colframe=base08, boxrule=0pt, leftrule=2.5pt,
  arc=2pt, top=5pt, bottom=5pt, left=8pt, right=8pt, breakable
}

% Syntax highlighting
\lstset{
  basicstyle=\ttfamily\footnotesize\color{base05},
  backgroundcolor=\color{base01},
  frame=single, rulecolor=\color{base02},
  keywordstyle=\bfseries\color{base0E},
  commentstyle=\itshape\color{base03},
  stringstyle=\color{base0B},
  breaklines=true, tabsize=2, xleftmargin=4pt, xrightmargin=4pt
}
```

### Clean TikZ Diagram & Flowchart Pattern

Always declare libraries explicitly, style nodes consistently with Base16 tokens, and avoid overlapping labels:

```latex
\begin{center}
\begin{tikzpicture}[
  node distance=10mm and 14mm,
  box/.style={rectangle, rounded corners=3pt, draw=base0D, fill=base01,
              text=base05, thick, minimum width=28mm, minimum height=9mm,
              align=center, font=\footnotesize\sffamily},
  accentbox/.style={box, draw=base07, fill=base07, text=base00, font=\footnotesize\sffamily\bfseries},
  arrow/.style={-{Stealth[length=2.4mm]}, thick, draw=base0D}
]
  \node[accentbox] (src) {Source Node\\(Encapsulate)};
  \node[box, right=of src] (mid) {Relay / Router\\(Forward)};
  \node[box, right=of mid] (dst) {Destination\\(Decapsulate)};

  \draw[arrow] (src) -- node[above, font=\scriptsize\color{base03}] {Header + Payload} (mid);
  \draw[arrow] (mid) -- node[above, font=\scriptsize\color{base03}] {Next Hop} (dst);
\end{tikzpicture}
\end{center}
```

## 3. HTML-to-PDF Standard (When HTML/CSS Is Preferred)

Use clean HTML + CSS rendered via WeasyPrint or headless Chromium (`--print-to-pdf`) when rapid layout iteration or multi-column crash-course grids are needed:

- Bind `:root { --base00: ... --base0F: ...; }` to the chosen theme from `references/themes-base16.md` (`ink-classic` default) and include `<meta name="generator" content="Study Forge (github.com/git404x)">` in `<head>`.
- Embed all diagrams as crisp **inline SVG** (`stroke="var(--base0D)"`, `fill="var(--base01)"`, `font-family: sans-serif`, `viewBox` properly sized). Never paste ASCII diagrams.
- Use CSS `@page { size: A4; margin: 13mm; @bottom-center { content: counter(page) " / " counter(pages); font-size: 8pt; color: var(--base03); } }`.
- Apply `break-inside: avoid` to callout cards, SVG diagrams, and table rows (`tr { break-inside: avoid; }`).
- For code blocks, bind syntax highlighting classes to Base16 slots (keyword `var(--base0E)`, string `var(--base0B)`, comment `var(--base03)`, background `var(--base01)`, `border: 1px solid var(--base02)`).

## 4. Mandatory Structure for Rapid Notes (Max 7-8 Pages)

1. **Header Strip (Compact, ~1.2in tall):** Subject Title, Course Code, Exam Scope, and Quick Unit Map. No wasted full cover page.
2. **Unit-by-Unit High-Density Sections (Pages 1-7):**
   - Concept summary with full-form acronyms.
   - Inline `[★ PYQ]` callouts with exact exam-writable bullet steps and worked numericals.
   - Compact comparison tables and crisp vector diagrams (TikZ or SVG).
3. **Final Page (Page 7 or 8) - Rapid Revision Sheet:**
   - Must-know 2-mark definitions & acronym cheat table.
   - Formula / complexity / protocol port-number bank.
   - Top repeated PYQs checklist.

## 5. Verification Checklist Before Delivery

- [ ] **Page Count Check:** Rapid Notes <= 8 pages (`pdfinfo` / `pypdf`). Full Notes has clean unit page breaks with no orphan headings.
- [ ] **Visual Inspection:** Render pages to PNG (`pdftoppm -png -r 150`) and inspect for clipped text, overlapping TikZ/SVG labels, awkward page splits, or overcrowded margins.
- [ ] **Acronym Check:** Key acronyms include full forms in parentheses.
- [ ] **Zero Emojis & Zero ASCII Art:** Only clean glyphs and vector diagrams present.
- [ ] **Zero Meta-Clutter:** No AI notes or workflow logs inside the PDF.
