# Study Forge: PDF, LaTeX, and Visual Rendering Guide

Load this reference ONLY when compiling **Rapid Notes (<= 7-8 pages)** or **Full Notes** into PDF, LaTeX, or Markdown deliverables.

## 1. Visual Design System (Dense Yet Breathable)

Every generated PDF must balance high information density with comfortable visual breathing room so long pre-exam reading never causes eye fatigue.

### Duotone / Tri-Tone Color Palette

Use a restrained, print-safe palette on a crisp white background (`#FFFFFF`):

- **Primary Ink (Body Text):** `#1A1D21` (near-black charcoal, softer than pure `#000000`)
- **Secondary Ink (Captions, Metadata, Borders):** `#4A5568` (muted slate gray)
- **Primary Accent (Headings, Rules, Diagram Strokes):** `#1E3A5F` (deep slate navy)
- **Soft Tint Fill (Callouts, Alternating Table Rows, Diagram Fills):** `#F4F7FA` (ice slate)
- **Hairline Border:** `#D5DDE6` (cool light gray)
- **Exam / PYQ Highlight Accent (Sparingly Only):** `#9B2C2C` (muted crimson) with tint `#FDF2F2`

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
- Keep tables clean: alternating row shading (`#F4F7FA`), crisp header bar (`#1E3A5F` with white text, or light slate `#E6EEF6` with dark navy bold text for print ink savings), never split mid-row across pages.

## 2. LaTeX + TikZ Toolchain (`latex-document-architect` Standard)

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

% Duotone / Tri-tone Palette
\definecolor{Ink}{HTML}{1A1D21}
\definecolor{Muted}{HTML}{4A5568}
\definecolor{Accent}{HTML}{1E3A5F}
\definecolor{Tint}{HTML}{F4F7FA}
\definecolor{Border}{HTML}{D5DDE6}
\definecolor{PyqRed}{HTML}{9B2C2C}
\definecolor{PyqTint}{HTML}{FDF2F2}

\color{Ink}
\linespread{1.22}
\setlength{\parskip}{5pt}
\setlength{\parindent}{0pt}

% Page-number-only footer
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyfoot[C]{\small\color{Muted}\thepage\ / \pageref{LastPage}}

% Clean section headings
\titleformat{\section}{\large\bfseries\color{Accent}}{\S\thesection\ }{0pt}{}[\vspace{2pt}{\color{Border}\titlerule[0.6pt]}]
\titleformat{\subsection}{\normalsize\bfseries\color{Ink}}{\thesubsection\ }{0pt}{}
\setlist{nosep, leftmargin=1.4em}

% Callout boxes
\newtcolorbox{intuitionbox}{
  colback=Tint, colframe=Accent, boxrule=0pt, leftrule=2.5pt,
  arc=2pt, top=5pt, bottom=5pt, left=8pt, right=8pt, breakable
}
\newtcolorbox{pyqbox}{
  colback=PyqTint, colframe=PyqRed, boxrule=0pt, leftrule=2.5pt,
  arc=2pt, top=5pt, bottom=5pt, left=8pt, right=8pt, breakable
}

% Syntax highlighting
\lstset{
  basicstyle=\ttfamily\footnotesize\color{Ink},
  backgroundcolor=\color{Tint},
  frame=single, rulecolor=\color{Border},
  keywordstyle=\bfseries\color{Accent},
  commentstyle=\itshape\color{Muted},
  stringstyle=\color{PyqRed},
  breaklines=true, tabsize=2, xleftmargin=4pt, xrightmargin=4pt
}
```

### Clean TikZ Diagram & Flowchart Pattern

Always declare libraries explicitly, style nodes consistently with the duotone palette, and avoid overlapping labels:

```latex
\begin{center}
\begin{tikzpicture}[
  node distance=10mm and 14mm,
  box/.style={rectangle, rounded corners=3pt, draw=Accent, fill=Tint,
              thick, minimum width=28mm, minimum height=9mm,
              align=center, font=\footnotesize\sffamily},
  accentbox/.style={box, fill=Accent, text=white, font=\footnotesize\sffamily\bfseries},
  arrow/.style={-{Stealth[length=2.4mm]}, thick, draw=Accent}
]
  \node[accentbox] (src) {Source Node\\(Encapsulate)};
  \node[box, right=of src] (mid) {Relay / Router\\(Forward)};
  \node[box, right=of mid] (dst) {Destination\\(Decapsulate)};

  \draw[arrow] (src) -- node[above, font=\scriptsize\color{Muted}] {Header + Payload} (mid);
  \draw[arrow] (mid) -- node[above, font=\scriptsize\color{Muted}] {Next Hop} (dst);
\end{tikzpicture}
\end{center}
```

## 3. HTML-to-PDF Standard (When HTML/CSS Is Preferred)

Use clean HTML + CSS rendered via WeasyPrint or headless Chromium (`--print-to-pdf`) when rapid layout iteration or multi-column crash-course grids are needed:

- Embed all diagrams as crisp **inline SVG** (`stroke="#1E3A5F"`, `fill="#F4F7FA"`, `font-family: sans-serif`, `viewBox` properly sized). Never paste ASCII diagrams.
- Use CSS `@page { size: A4; margin: 13mm; @bottom-center { content: counter(page) " / " counter(pages); font-size: 8pt; color: #4A5568; } }`.
- Apply `break-inside: avoid` to callout cards, SVG diagrams, and table rows (`tr { break-inside: avoid; }`).
- For code blocks, apply clean syntax highlighting classes (keyword `#1E3A5F`, string `#9B2C2C`, comment `#64748B`, background `#F4F7FA`, `border: 1px solid #D5DDE6`).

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
