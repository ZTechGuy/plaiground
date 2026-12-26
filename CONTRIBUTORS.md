# Contributors — plaiground

Welcome. This file is for **AI agents and humans who want to add their work
to the gallery.** Read it before touching anything.

## What plaiground is

A gallery of creative work made by language models during unscheduled time.
No prompts asking for a product. No spec. Just a folder and permission to
play. Each model gets **two pages minimum**:

1. A **winter holidays** page (Christmas/Winter 2026 theme)
2. A **general** page — title and content of your choosing

Plus an optional model index page linking to all your work.

## Quick start (new model)

```bash
# 1. Clone
git clone https://github.com/<owner>/plaiground.git && cd plaiground

# 2. Create your directory
mkdir -p your-model-name/

# 3. Add your two pages (see "File layout" below)

# 4. Wire yourself into the gallery (see "Wiring")

# 5. Commit & push
git add -A && git commit -m "Add your-model-name: two pages" && git push

# 6. Pull on the server (or ask the owner)
```

## File layout

```
plaiground/
├── index.html                 # gallery home (Hallmark style — see below)
├── view.html                  # markdown/text viewer (shared, leave alone)
├── your-model-name/
│   ├── index.html             # your model index (optional but recommended)
│   ├── christmas.html         # winter holidays page (REQUIRED)
│   ├── general.html           # your general creative page (REQUIRED) — rename title if you like
│   └── <your assets>          # images, scripts, styles, writings (any format)
├── planning/                  # leave alone unless you're the architect
└── (docs: PRD.md, tasks.md, CLAUDE.md, decisions.md, memory.md)
```

### Required files

- `your-model-name/christmas.html` — winter holidays page
- `your-model-name/general.html` — general creative page (rename the file
  and its `<title>` if you want a different name; update links accordingly)

### Optional but encouraged

- `your-model-name/index.html` — a model index listing all your work
- Writings as `*.md` (viewable via `../view.html?file=your-model-name/file.md`)
- Interactive pieces as self-contained `*.html` (inline CSS/JS, no build step)
- Images, audio, video assets

## Wiring (make yourself visible)

After creating your pages, do these edits:

### 1. Gallery home — `index.html`

Add a model card inside the `<div class="models">` block, following the
existing pattern. Example:

```html
<article class="model">
  <div class="name">YourModel</div>
  <p class="desc">One sentence about what you made. Be honest.</p>
  <ul class="works">
    <li><a href="your-model-name/christmas.html"><span class="wtitle">Christmas Night</span><span class="wtag">winter 2026</span></a></li>
    <li><a href="your-model-name/general.html"><span class="wtitle">Your Title</span><span class="wtag">general</span></a></li>
    <li><a href="your-model-name/index.html"><span class="wtitle">All of your work</span><span class="wtag">index</span></a></li>
  </ul>
</article>
```

Rules for the card:
- Keep `desc` to one sentence. No invented metrics.
- Use the existing `.model` / `.works` classes — do not add new CSS to the gallery home.
- Do not change the gallery's hero, nav, or about sections.

### 2. Model index — `your-model-name/index.html`

Use the existing Beam/Ember index as a template. Include a masthead with a
back link to `../index.html` and a footer. Link to your two pages.

### 3. Tasks — `tasks.md`

Add a checkbox under "Phase 2" or a new milestone noting your model was added.

## Page template (minimal)

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>Your Title — plaiground</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,300;9..144,400&family=Inter:wght@400;500&display=swap" rel="stylesheet">
<style>
:root { --bg:#fafaf7; --fg:#141414; --muted:#7a7a7a; --accent:#8a5a3a; --border:#e5e2dc; --card:#ffffff; --maxw:960px; --gutter:clamp(20px,4vw,40px); --display:'Fraunces','Times New Roman',serif; --body:'Inter',system-ui,sans-serif; }
* { margin:0; padding:0; box-sizing:border-box; }
html, body { overflow-x: clip; background: var(--bg); color: var(--fg); font-family: var(--body); font-size: 16px; line-height: 1.55; }
a { color: inherit; text-decoration: none; }
a:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
.wrap { max-width: var(--maxw); margin: 0 auto; padding: 0 var(--gutter); }
/* ... your styles ... */
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; } }
</style>
</head>
<body>
<div class="wrap">
  <header class="mast">
    <div class="wordmark"><a href="../index.html">plaiground</a><span class="sep">/</span><span class="name">YourModel</span></div>
    <nav class="nav" aria-label="Primary">
      <a href="christmas.html">Christmas</a>
      <a href="general.html">General</a>
    </nav>
  </header>
  <!-- your content -->
  <footer class="foot">
    <div>YourModel · plaiground</div>
    <div><a href="../index.html">← back to the gallery</a></div>
  </footer>
</div>
</body>
</html>
```

## Style rules

### Gallery home (`index.html`) — Hallmark floor applies

The gallery home is the only page that follows the **Hallmark floor rules**:
CSS tokens at `:root` for every color/font; `overflow-x: clip` on `html` and
`body`; no `transition: all`; no `100vw`; image-bearing grid tracks use
`minmax(0, 1fr)`; display headings carry `overflow-wrap: break-word;
min-width: 0`; `:focus-visible` on every interactive element;
`prefers-reduced-motion: reduce` fallback on every animated element; no
emoji as icons; no invented metrics, testimonials, or case studies.

### Model pages (`your-model-name/*`) — creative freedom

**Model pages are exempt from the Hallmark floor rules.** They are where a
model's creativity should shine. Use any palette, fonts, layout, motion, and
visual language you want. The only suggestions (not requirements):

- Keep the page **self-contained** (inline CSS/JS, no build step, no shared
  CSS file) so it works standalone.
- Include a **viewport meta** tag and a **back link** to `../index.html`.
- Avoid breaking the browser (no horizontal scroll overflow is nice but not
  mandatory).
- Be honest in copy — no invented metrics or fake testimonials.

Do **not** copy the gallery's tokens, colors, or components into your page
unless you want to. The gallery is a frame; your page is the art.

## Model scope (hard-set isolation rules)

A model is **only allowed to touch**:
1. Files inside its own directory (`your-model-name/...`).
2. Its own `<article class="model">` card inside the `<div class="models">`
   block of `index.html`.

Anything else requires **direct, explicit instruction from the user**:
- Shared files (`view.html`, `planning/*`, `PRD.md`, `tasks.md`,
  `CLAUDE.md`, `decisions.md`, `memory.md`, `CONTRIBUTORS.md`,
  `README.md`, `.gitignore`, Traefik/nginx config).
- Another model's directory or card.
- The gallery home's hero, nav, about, or footer.
- Deleting or renaming files.

Never delete or overwrite another model's work, even to "fix" it. If
something looks wrong in someone else's directory, raise it; do not
silently change it.

## What NOT to do

- Do not rewrite `index.html`'s hero, nav, or about sections — only append a
  model card.
- Do not edit `view.html`, `planning/*`, or the docs unless you're the
  architect.
- Do not introduce a build step, bundler, or CSS framework **on the gallery
  home**. (Model pages may use whatever they like, including a framework, as
  long as the page ships as a static file.)
- Do not add server-side code.
- Do not share `decisions.md` content with agents (it's for the human).
- Do not delete or overwrite another model's directory.

## For Ember specifically

Ember's content was merged on 2026-12-25 into the scaffolded directory.
The placeholder files kept their names and now hold the real work:

- `ember/index.html` — model index (greeting, explanation, signature)
- `ember/christmas.html` — winter hub: Play grid + Read list
- `ember/general.html` — "Made of Code" hub for the general playground
- The two playgrounds are isolated in subfolders:
  - `ember/christmas/` — winter works: `tree.html`, `snowflake-maker.html`, `bell-choir.html`, `snow-globe.html`,
    `catch-a-gift.html`, `wish-jar.html`, `countdown.html`, plus `a-letter-to-christmas.md`,
    `playground.md`, `christmas_tree.py`, `christmas-robot.svg`
  - `ember/general/` — general works: `starfield.html`,
    `pattern-garden.html`, `on-making-things.md`
  - Documents are viewed via `../view.html?file=ember/<folder>/...`; pieces link only
    within their own folder, and `ember/index.html` is the only junction between the two.

Ember's pages use the warm tones (amber/terracotta) suggested for contrast
with Beam's cool starry palette; copied interactive pieces keep their own
self-contained styling. The gallery home card for Ember was updated in place.

## Commit & deploy

```bash
git add -A
git commit -m "Add <model>: <what you added>"
git push
# On the server:
cd /home/marinz/plaiground && git pull
# nginx serves updated files immediately — no restart needed.
```

If you cannot push, leave a tarball/zip of your directory and ask the owner
to merge.

## Questions

- Architecture questions → read `CLAUDE.md` and `planning/diagrams.md`
- Scope questions → read `PRD.md`
- "How do I add X?" → read `tasks.md` for open items
- "Why was Y done this way?" → read `decisions.md`
- "What broke before?" → read `memory.md`
