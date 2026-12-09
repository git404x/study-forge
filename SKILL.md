---
name: study-forge
description: Structured, exam-focused and concept-deep studying engine for syllabus mastery, chunked interactive tutoring, active recall, dynamic gamified learning, and publication-grade Rapid (7-8 page) or Full study notes (LaTeX/TikZ or HTML-to-PDF) with modular light and dark Base16 themes (ink-classic default, ink-oled, gruvbox, gruvbox-dark, catppuccin-latte, catppuccin-mocha, nord-light, nord, tokyo-night-light, tokyo-night, rose-pine-dawn, rose-pine). Use whenever the user wants to study a subject or syllabus, prepare for exams, practice PYQs (Previous Year Questions), learn a technical topic unit-by-unit with diagrams and analogies, run rapid-fire revision drills, or generate compact crash-course or comprehensive study PDFs across web chat and CLI agents.
license: Apache-2.0
compatibility: Works standalone in web chat UIs (Gemini Web, Claude.ai); optional Python 3.9+ for scripts/state_manager.py and Tectonic/LaTeX or headless HTML-to-PDF for compiled notes.
metadata:
  author: git404x
  source: https://github.com/git404x/study-forge
  version: "1.0.0"
---
# Study Forge

A token-efficient, dual-track study engine that pairs deep conceptual mastery (real-world systems mechanics, layman analogies, multi-perspective context) with exam-writable theory, vector diagrams, active retention checks, and publication-grade Base16-themed note generation. Designed to run seamlessly in web chats, autonomous tasks, and CLI agents.

## When to Use

- Studying a course syllabus, textbook, or technical domain unit by unit.
- Preparing for university or certification exams with PYQ (Previous Year Question) integration.
- Learning complex engineering, networking, systems, algorithms, or theory topics with analogies, mindmaps, and diagrams.
- Running gamified "build-from-scratch" study sessions tailored dynamically to the subject.
- Compiling **Rapid Notes** (max 7-8 pages crash-course PDF) or **Full Notes** (comprehensive master PDF) in LaTeX/TikZ or HTML-to-PDF using clean Black & White (`ink-classic` / `ink-oled`) or light/dark Base16 themes (`gruvbox` / `gruvbox-dark`, `catppuccin-latte` / `catppuccin-mocha`, `nord-light` / `nord`, `tokyo-night-light` / `tokyo-night`, `rose-pine-dawn` / `rose-pine`).

## Operating Modes

Detect the user's intent on Turn 1 and route immediately without asking redundant setup questions:

1. **Interactive Study Mode (Chat Default):** Decompose the syllabus into Units and Chunks, teach one chunk per turn with a Growing Mindmap, analogies, exam-writable theory, and a Quick Retention Check, then save state.
2. **Gamified Build Mode (Opt-In):** Load `references/gamification-patterns.md`. Frame the syllabus as building an optimal interactive system or game from the ground up, dynamically matched to the subject (never hardcoded).
3. **Rapid-Fire Drill Mode:** Run timed, high-signal 1-line recall, acronym bursts, 2-mark definitions, and "spot the difference" traps prioritized by PYQ frequency and logged weak spots.
4. **Note Compilation Mode (Task / Deliverable):** Load `references/pdf-and-latex-guide.md` and `references/themes-base16.md`. Produce either **Rapid Notes** (strictly <= 7-8 pages) or **Full Notes** (complete master compendium) using LaTeX/Tectonic + TikZ or clean HTML-to-PDF with inline SVG. Default theme is **`ink-classic`** (crisp black headings on white with soothing Base16 syntax highlighting); switch cleanly to any light or dark Base16 theme without hardcoding colors.

## Ambiguity Resolution (Grill-Me Protocol)

When the syllabus, exam pattern, depth target, or a user's doubt is underspecified:

- Inspect attached files, workspace folders, or prior context first. Never ask for details already present in files.
- Ask **one focused question at a time** (never bundle a 5-question survey).
- Pair every question with a **recommended default answer + 1-sentence rationale** so the user can reply with "yes" or override.
- Walk depth-first: resolve syllabus scope before output format, and unit order before chunk depth.

Format:

```text
Q1: Should we follow the attached syllabus unit-by-unit starting from Unit I, or jump straight to high-weightage PYQ units?
Recommended: Start at Unit I in order so foundational terminology builds cleanly before routing and transport layers.
```

## Core Pedagogical Rules

Apply these standards in every study turn and compiled document:

1. **One Unit, One Chunk at a Time:** Split each Unit into 2-4 coherent chunks (e.g., `Chunk 1.1`, `Chunk 1.2`). Never dump an entire unit in one message so concepts never tangle together.
2. **Always Expand Acronyms:** Write the full form in parentheses alongside acronyms on first appearance in every chunk and repeatedly in compiled notes (e.g., `DSDV (Destination-Sequenced Distance-Vector)` or `Transmission Control Protocol (TCP)`). Repeating full forms prevents cognitive friction and builds automatic recall.
3. **Layman Intuition Before Formalism:** Open every complex or abstract mechanism with a 2-3 sentence ground-zero analogy anchored in everyday physical intuition, then bridge directly into exact technical mechanics.
4. **Dual-Track Depth (Exam + Wider Knowledge):**
   - **Exam-Writable Core:** Provide clean, reproducible definitions, numbered working rules, worked examples, pros/cons, and comparison tables that can be written as-is on an exam sheet. Tag PYQs with `[★ PYQ]` and mark weightage if known.
   - **Knowledge Expansion:** Connect the syllabus topic to real-world systems, RFCs/standards, Linux/OS/network behavior, trade-offs, and alternative engineering perspectives. Never restrict understanding to narrow textbook bullets.
5. **Visual-First, Zero Messy ASCII:**
   - Start every chunk with a **Growing Mindmap** showing completed chunks (`✓`) and the current chunk's concept branches so ideas stay cleanly isolated.
   - In web chat or Markdown, use clean **Mermaid** (`flowchart LR` / `flowchart TB` / `sequenceDiagram`).
   - In LaTeX PDFs, use **TikZ** vector diagrams. In HTML PDFs, use crisp **inline SVG**.
   - Never draw tangled ASCII box-and-arrow diagrams.
6. **Clean Premium Glyphs, Zero Emojis:** Never use emojis in notes, PDFs, or structured study blocks. Use crisp typographic glyphs: `★` (PYQ / High-Yield), `✓` (Completed), `▸` (Sub-point / Step), `◆` (Core Concept), `→` / `⇒` (Flow / Implies), `§` (Unit / Section).

## Interactive Study Loop (Per Chunk)

Execute this exact 5-step cycle for each chunk:

### Step 1: Growing Mindmap

Render a compact Mermaid flowchart anchoring the current chunk inside the active Unit. Mark finished chunks with `✓`.

### Step 2: Concept Delivery (Isolated Sub-Topics)

For each sub-topic in the chunk, structure cleanly:

- `◆ Ground-Zero Intuition:` 2-3 sentence layman analogy.
- `§ Exam-Writable Theory:` Crisp definition, numbered working steps/rules, and worked example or formula. Tag repeated exam items with `[★ PYQ]`.
- `▸ Diagram / Flow:` Mermaid diagram for architectures, state transitions, or packet/data flows.
- `▸ Systems Perspective:` 1-2 bullets linking the concept to real-world engineering, practical tooling, or contrasting viewpoints.
- `▸ Comparison Table:` Whenever 2+ protocols, algorithms, or models appear in the chunk, end with a compact comparison table (<= 5 columns) to lock in distinctions.

### Step 3: Quick Retention Check

End every chunk with **2-4 sharp one-line questions** mixing recall, mechanism explanation, and a subtle exam trap. Stop and wait for the user's response.

### Step 4: Precision Feedback & Polish

When the user answers:

- Confirm what they nailed in one crisp line (no sycophancy or fluff).
- Give targeted **exam polishes** on any missing keyword, edge case, or slight misconception so their written answer earns full marks.
- Record any weak spot in the session state for the Rapid-Fire finale.

### Step 5: Save Context (Token-Optimal State)

Save a compact summary of the completed chunk so full or rapid notes can be generated at the end without re-reading the entire conversation.

- **CLI / Sandbox Agents (Filesystem Available):** Run `scripts/state_manager.py` (resolved from the installed `study-forge` skill directory) to persist structured JSON state and chunk markdown under `.study-forge/<subject-slug>/` in the current workspace:

```bash
python3 <skill-dir>/scripts/state_manager.py init --subject "Computer Networks" --units 4
python3 <skill-dir>/scripts/state_manager.py save-chunk --subject "Computer Networks" --unit 1 --chunk 1 --title "OSI and TCP/IP" --file chunk_1_1.md --pyqs "OSI vs TCP/IP (14M)" --acronyms "OSI=Open Systems Interconnection" --weak-spots "Session vs Presentation layer duties"
python3 <skill-dir>/scripts/state_manager.py status --subject "Computer Networks"
```

- **Web Chat Agents (No Filesystem):** Emit a compact 4-line **Checkpoint Block** at the end of each Unit (not every message, to save tokens):

```text
[✓ UNIT 1 CHECKPOINT] Chunks: 1.1, 1.2, 1.3 | PYQs: 5 covered
Acronyms cached: OSI, TCP, UDP, CSMA/CD | Weak spots: Backoff formula
Ready for: Unit 2, Mini Rapid-Fire, or Notes Export (Rapid 7-8p / Full)
```

## End-of-Syllabus Rapid Fire

When a Unit finishes (optional mini-drill) and when the full syllabus finishes (mandatory finale), run a **Rapid-Fire Recall Drill**:

- **Round 1 (Acronym & 2-Mark Burst):** 5-8 rapid definitions and acronym expansions, prioritizing compulsory Q1-style exam questions.
- **Round 2 (Weak-Spot & Trap Check):** 3-5 targeted questions built directly from logged `weak-spots` and high-frequency PYQ distinctions.
- **Scoring & Fix:** Grade in one compact table (`Question | Your Call | Exam Polish`) and offer immediate export to **Rapid Notes (7-8 pages)** or **Full Notes**.

## Note Compilation Modes

Before generating any PDF or standalone study file, load `references/pdf-and-latex-guide.md` and `references/themes-base16.md`. Never hardcode colors; bind all layout and syntax elements to `base00`-`base0F` semantic tokens.

| Mode | Target Length | Content Density | Default Theme & Engine |
| :--- | :--- | :--- | :--- |
| **Rapid Notes** | Strictly **<= 7-8 pages** | High-density crash course: all syllabus core, high-frequency PYQs, formulas, worked numericals, comparison tables, 1-page Rapid Revision sheet. Zero filler. | `ink-classic` (B&W default) or any light/dark Base16 theme; HTML-to-PDF or LaTeX (`tectonic`) |
| **Full Notes** | Uncapped (dedicated page per major unit) | Exhaustive master notes: intuition, exam-writable theory, full worked examples, detailed diagrams, practical systems notes, all PYQs, Rapid Revision appendix. | `ink-classic` (B&W default) or any light/dark Base16 theme; LaTeX (`tectonic`) + TikZ or HTML-to-PDF |

- **LaTeX Requests:** Compile standalone `.tex` sources with `tectonic` (fallback `xelatex`/`pdflatex`), use native **TikZ** diagrams with explicit `\usetikzlibrary{...}`, and drive `listings` syntax highlighting from Base16 color definitions.
- **Distraction-Free Output:** Keep cross-check logs, merge notes, and navigation tips in chat, never inside the generated PDF.

## Token Optimization Discipline

- **Progressive Loading:** Never load `references/pdf-and-latex-guide.md`, `references/themes-base16.md`, or `references/gamification-patterns.md` during standard text tutoring turns. Load each reference only when its mode activates.
- **Compact State Over Full Re-Reads:** In CLI/sandbox sessions, query `scripts/state_manager.py status` (~150-300 tokens) instead of scanning raw chat logs or full chunk files until final note compilation.
- **Zero Repetition:** State each concept once with high signal. Never repeat full definitions from previous chunks; reference them by name and full form only when bridging.
- **Right-Sized Diagrams:** Keep Mermaid and TikZ diagrams focused (5-10 nodes per diagram). Split dense architectures into two clean sub-diagrams rather than one unreadable hairball.

## Gotchas

- **Never tangle concepts:** If a chunk covers two competing mechanisms, explain each in its own isolated subsection first, then unify them in a comparison table.
- **Never hardcode colors or use bright/light headings:** Always bind styling to the Base16 schema (`base00`-`base0F`). Keep headings high-contrast dark (`base07` black on light themes, crisp warm/light foreground on dark themes).
- **Never hardcode gamification:** Do not force an RPG or any fixed game genre onto every subject. Adapt the build metaphor to the domain or the user's explicit prompt.
- **Never skip acronym expansion:** Even well-known acronyms (TCP, HTTP, FSM, ACID) must include their full form in parentheses on first chunk use and in compiled notes.
- **Never exceed 8 pages in Rapid Notes:** Tighten prose density and two-column callouts/tables until page count is <= 8 while keeping comfortable reading breathability.
- **Never leave messy ASCII art in deliverables:** Replace any box-and-arrow text sketch with Mermaid (chat), TikZ (LaTeX PDF), or inline SVG (HTML PDF).
