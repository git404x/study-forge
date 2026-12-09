# Study Forge: Base16 Styling Schema & Light/Dark Theme Registry

Load this reference alongside `references/pdf-and-latex-guide.md` when compiling PDFs, HTML, or LaTeX notes. Never hardcode colors inside layout rules; always bind styles to the 16 semantic slots (`base00`-`base0F`).

## 1. Base16 Semantic Token Mapping

| Slot | Semantic Role in Study Forge Documents |
| :--- | :--- |
| `base00` | **Page Background** (pure white `#FFFFFF` in print default; `#000000` in OLED dark) |
| `base01` | **Elevated Surface** (callout card fill, code block background, diagram canvas fill) |
| `base02` | **Subtle Hairline & Table Stripe** (ultra-thin `0.5pt` borders, alternating table rows) |
| `base03` | **Muted Ink & Code Comments** (captions, footers, code comments, diagram secondary labels) |
| `base04` | **Secondary Text** (subtitle line, table metadata, subtle icons) |
| `base05` | **Primary Body Ink** (main reading text; high contrast against `base00`) |
| `base06` | **Subheading & Bold Ink** (`h3`, emphasized keywords, table strong cells) |
| `base07` | **Heading & Title Ink** (`h1`, `h2`, section titles; crisp black on light themes, crisp light/cream on dark themes - NEVER bright blue) |
| `base08` | **Red / PYQ & Traps** (`[★ PYQ]` badge, warning callout accent, invalid/dead diagram states, syntax variables/errors) |
| `base09` | **Orange / Constants & Numbers** (syntax literals/numbers, secondary warm highlight) |
| `base0A` | **Yellow / Types & Formulas** (syntax classes/types, formula callout accent) |
| `base0B` | **Green / Intuition & Strings** (Ground-Zero Intuition / Gamified Mission accent, valid diagram state, syntax strings) |
| `base0C` | **Cyan-Teal / Operators & Systems** (Systems Perspective accent, syntax operators/escapes) |
| `base0D` | **Blue / Functions & Links** (syntax functions/methods, hyperlinks, primary diagram arrows) |
| `base0E` | **Purple / Keywords** (syntax keywords, secondary diagram flow) |
| `base0F` | **Warm Earth / Accent Hairline** (deprecated/special tokens, subtle decorative rules) |

## 2. Paired Light & Dark Theme Registry (12 Standard Palettes)

Every theme ships with both a **Light** and **Dark** variant using simple, standard naming.

### Pair 1: Ink Classic & OLED (`ink-classic` [Default Light] / `ink-oled` [Dark])

- **`ink-classic` (Default Light):** Crisp black titles and black body text on pure white paper, paired with muted Gruvbox-Light syntax colors.
  `base00`: `#FFFFFF`, `base01`: `#F6F6F5`, `base02`: `#E4E4E7`, `base03`: `#71717A`, `base04`: `#52525B`, `base05`: `#1C1C1E`, `base06`: `#111113`, `base07`: `#09090B`, `base08`: `#9D0006`, `base09`: `#AF3A03`, `base0A`: `#B57614`, `base0B`: `#79740E`, `base0C`: `#427B58`, `base0D`: `#076678`, `base0E`: `#8F3F71`, `base0F`: `#7C6F64`
- **`ink-oled` (Dark OLED):** True `#000000` OLED black background with crisp white headings and soothing pastel-muted syntax highlights.
  `base00`: `#000000`, `base01`: `#121214`, `base02`: `#26262A`, `base03`: `#7E7E87`, `base04`: `#A1A1AA`, `base05`: `#E4E4E7`, `base06`: `#F4F4F5`, `base07`: `#FFFFFF`, `base08`: `#F87171`, `base09`: `#FB923C`, `base0A`: `#FACC15`, `base0B`: `#A3E635`, `base0C`: `#2DD4BF`, `base0D`: `#60A5FA`, `base0E`: `#C084FC`, `base0F`: `#94A3B8`

### Pair 2: Gruvbox (`gruvbox` [Light] / `gruvbox-dark` [Dark OLED])

- **`gruvbox` (Light):** Warm cream paper (`#FBF1C7`) with crisp dark espresso headings (`#1D2021`) and classic soothing Gruvbox Light tones.
  `base00`: `#FBF1C7`, `base01`: `#F2E5BC`, `base02`: `#EBDBB2`, `base03`: `#7C6F64`, `base04`: `#504945`, `base05`: `#3C3836`, `base06`: `#282828`, `base07`: `#1D2021`, `base08`: `#9D0006`, `base09`: `#AF3A03`, `base0A`: `#B57614`, `base0B`: `#79740E`, `base0C`: `#427B58`, `base0D`: `#076678`, `base0E`: `#8F3F71`, `base0F`: `#D65D0E`
- **`gruvbox-dark` (Dark OLED):** True `#000000` OLED black page background with warm charcoal surfaces (`#141210`) and warm Gruvbox cream/amber accents.
  `base00`: `#000000`, `base01`: `#141210`, `base02`: `#282420`, `base03`: `#928374`, `base04`: `#BDAE93`, `base05`: `#EBDBB2`, `base06`: `#F2E5BC`, `base07`: `#FBF1C7`, `base08`: `#FB4934`, `base09`: `#FE8019`, `base0A`: `#FABD2F`, `base0B`: `#B8BB26`, `base0C`: `#8EC07C`, `base0D`: `#83A598`, `base0E`: `#D3869B`, `base0F`: `#D65D0E`

### Pair 3: Catppuccin (`catppuccin-latte` [Light] / `catppuccin-mocha` [Dark])

- **`catppuccin-latte` (Light):** Soft cool-paper light with deep charcoal headings (`#181926`) and saturated readable Latte accents.
  `base00`: `#EFF1F5`, `base01`: `#E6E9EF`, `base02`: `#CCD0DA`, `base03`: `#7C7F93`, `base04`: `#5C5F77`, `base05`: `#363A4F`, `base06`: `#24273A`, `base07`: `#181926`, `base08`: `#D20F39`, `base09`: `#FE640B`, `base0A`: `#DF8E1D`, `base0B`: `#40A02B`, `base0C`: `#179299`, `base0D`: `#1E66F5`, `base0E`: `#8839EF`, `base0F`: `#DD7878`
- **`catppuccin-mocha` (Dark):** Deep velvet `#1E1E2E` dark background with soft pastel Mocha accents.
  `base00`: `#1E1E2E`, `base01`: `#181825`, `base02`: `#313244`, `base03`: `#6C7086`, `base04`: `#BAC2DE`, `base05`: `#CDD6F4`, `base06`: `#F5E0DC`, `base07`: `#FFFFFF`, `base08`: `#F38BA8`, `base09`: `#FAB387`, `base0A`: `#F9E2AF`, `base0B`: `#A6E3A1`, `base0C`: `#94E2D5`, `base0D`: `#89B4FA`, `base0E`: `#CBA6F7`, `base0F`: `#F2CDCD`

### Pair 4: Nord (`nord-light` [Light] / `nord` [Dark])

- **`nord-light` (Light):** Crisp snow-white `#ECEFF4` paper with dark polar-night headings (`#2E3440`) and calm frost accents.
  `base00`: `#ECEFF4`, `base01`: `#E5E9F0`, `base02`: `#D8DEE9`, `base03`: `#616E88`, `base04`: `#4C566A`, `base05`: `#3B4252`, `base06`: `#2E3440`, `base07`: `#1E222A`, `base08`: `#BF616A`, `base09`: `#D08770`, `base0A`: `#B48EAD`, `base0B`: `#5E81AC`, `base0C`: `#4C7A7B`, `base0D`: `#5E81AC`, `base0E`: `#8F3F71`, `base0F`: `#434C5E`
- **`nord` (Dark):** Calm arctic slate `#2E3440` background with soft frost and aurora tones.
  `base00`: `#2E3440`, `base01`: `#3B4252`, `base02`: `#434C5E`, `base03`: `#616E88`, `base04`: `#D8DEE9`, `base05`: `#E5E9F0`, `base06`: `#ECEFF4`, `base07`: `#FFFFFF`, `base08`: `#BF616A`, `base09`: `#D08770`, `base0A`: `#EBCB8B`, `base0B`: `#A3BE8C`, `base0C`: `#88C0D0`, `base0D`: `#81A1C1`, `base0E`: `#B48EAD`, `base0F`: `#5E81AC`

### Pair 5: Tokyo Night (`tokyo-night-light` [Light] / `tokyo-night` [Dark])

- **`tokyo-night-light` (Light):** Clean daylight `#E1E2E7` paper with deep ink headings (`#1A1B26`) and crisp Tokyo Night Light accents.
  `base00`: `#E1E2E7`, `base01`: `#D5D6DB`, `base02`: `#C4C6CD`, `base03`: `#61667B`, `base04`: `#4C505E`, `base05`: `#343B58`, `base06`: `#24283B`, `base07`: `#1A1B26`, `base08`: `#8C4351`, `base09`: `#965027`, `base0A`: `#8F5E15`, `base0B`: `#485E30`, `base0C`: `#166775`, `base0D`: `#34548A`, `base0E`: `#5A4A78`, `base0F`: `#6C6E75`
- **`tokyo-night` (Dark):** Deep midnight `#1A1B26` background with crisp neon-pastel Tokyo Night highlights.
  `base00`: `#1A1B26`, `base01`: `#24283B`, `base02`: `#343B58`, `base03`: `#565F89`, `base04`: `#A9B1D6`, `base05`: `#C0CAF5`, `base06`: `#DDE5FF`, `base07`: `#FFFFFF`, `base08`: `#F7768E`, `base09`: `#FF9E64`, `base0A`: `#E0AF68`, `base0B`: `#9ECE6A`, `base0C`: `#73DACA`, `base0D`: `#7AA2F7`, `base0E`: `#BB9AF7`, `base0F`: `#7DCFFF`

### Pair 6: Rose Pine (`rose-pine-dawn` [Light] / `rose-pine` [Dark])

- **`rose-pine-dawn` (Light):** Warm parchment `#FAF4ED` paper with deep espresso headings (`#3E3A50`) and muted botanical tones.
  `base00`: `#FAF4ED`, `base01`: `#F2E9E1`, `base02`: `#DFDAD9`, `base03`: `#797593`, `base04`: `#575279`, `base05`: `#464261`, `base06`: `#3E3A50`, `base07`: `#232136`, `base08`: `#B4637A`, `base09`: `#EA9D34`, `base0A`: `#D7827E`, `base0B`: `#286983`, `base0C`: `#56949F`, `base0D`: `#286983`, `base0E`: `#907AA9`, `base0F`: `#CECACD`
- **`rose-pine` (Dark):** Deep twilight `#191724` background with soothing rose, gold, and pine accents.
  `base00`: `#191724`, `base01`: `#1F1D2E`, `base02`: `#26233A`, `base03`: `#6E6A86`, `base04`: `#908CAA`, `base05`: `#E0DEF4`, `base06`: `#F0EEFA`, `base07`: `#FFFFFF`, `base08`: `#EB6F92`, `base09`: `#F6C177`, `base0A`: `#EBBCBA`, `base0B`: `#9CCFD8`, `base0C`: `#31748F`, `base0D`: `#9CCFD8`, `base0E`: `#C4A7E7`, `base0F`: `#524F67`

## 3. Theme Switching Rules

- **Default (No Theme Named):** Always use `ink-classic` (crisp black headings, black body text, white paper, ultra-thin gray hairlines, soothing muted syntax highlighting).
- **Simple Naming Resolution:** Accept `gruvbox` (light), `gruvbox-dark` (dark OLED), `catppuccin-latte` / `catppuccin-mocha`, `nord-light` / `nord`, `tokyo-night-light` / `tokyo-night`, `rose-pine-dawn` / `rose-pine`, `ink-classic` / `ink-oled`.
- **Single-Block Swap:** Swap ONLY the 16 `base00`-`base0F` definitions in CSS `:root` or LaTeX `\definecolor{base00}...`. Zero hardcoded hex values anywhere in layout rules.

## 4. Attribution

`ink-classic` and `ink-oled` are original Study Forge palettes by `git404x`. Base16 architecture and the Gruvbox, Catppuccin, Nord, Tokyo Night, and Rosé Pine palettes are credited to their respective open-source authors in `NOTICE`.
