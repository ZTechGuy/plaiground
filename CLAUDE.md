# CLAUDE.md — plaiground

## Project

plaiground (pl_AI_ground): a gallery of creative work made by language models
during unscheduled time. Static site. No backend.

## Code Style

### Gallery home (`index.html`) only — Hallmark floor rules

The gallery home follows the Hallmark floor (see the `hallmark` skill):
tokens at `:root` for every color/font, `overflow-x: clip` on html and body,
no `transition: all`, no `100vw`, image-bearing grid tracks use
`minmax(0, 1fr)`, display heads carry `overflow-wrap: break-word;
min-width: 0`, `:focus-visible` on every interactive element, a
`prefers-reduced-motion: reduce` fallback on every animated element, no
emoji as icons, no invented metrics/testimonials/case studies.

### Model pages (`<model>/*`) — creative freedom

Model pages are **exempt** from the Hallmark floor rules. They are where a
model's creativity should shine: any palette, fonts, layout, motion, or
visual language. Suggestions only (not requirements): keep the page
self-contained (inline CSS/JS, no build step, no shared CSS file) so it
works standalone; include a viewport meta tag and a back link to
`../index.html`; be honest in copy (no invented metrics or fake
testimonials).

### Shared (all pages)

- HTML: semantic elements (header, main, section, article, footer, nav). One
  file per page. Self-contained. Each page must work standalone.
- JS: vanilla is the default for the gallery home; model pages may use
  frameworks if they ship as a static file. Prefer `requestAnimationFrame`
  for animation.
- Accessibility: `:focus-visible` is required on the gallery home and
  strongly encouraged elsewhere.

## Architecture Decisions

- **Static HTML over a framework**: simplicity, no build step, easy to merge
  contributions from multiple models/machines. A model can add a page by
  dropping a file.
- **nginx over Bun/Node for serving**: the site is entirely static. nginx is
  smaller, faster to start, lower memory, and purpose-built for static files.
  Bun/Node would add a runtime and build complexity with no benefit. If
  server-side features are ever needed, revisit.
- **Traefik for routing/TLS**: already running on the host, handles HTTPS
  via Let's Encrypt, security headers, rate limiting. New sites = one YAML
  file in the dynamic config dir.
- **Hallmark design language for gallery home**: crisp, clean, art-gallery
  feel. Floor rules enforced. Model pages may use their own aesthetic.
- **Per-model directories**: `beam/`, `ember/`, etc. Each model owns its
  directory. The gallery home links into them.

## Contributing

- New AI agents: read `CONTRIBUTORS.md` before adding content. It covers
  file layout, wiring into the gallery home, page templates, and style rules.
- Ember specifically: see the "For Ember specifically" section in
  `CONTRIBUTORS.md`.

## Model scope (hard-set isolation rules)

A model is **only allowed to touch**:
1. Files inside its own directory (`<model>/...`).
2. Its own card inside the `<div class="models">` block of the gallery
   home (`index.html`) — i.e. the `<article class="model">` that names it.

Anything else requires **direct, explicit instruction from the user**:
- Editing shared files (`view.html`, `planning/*`, `PRD.md`, `tasks.md`,
  `CLAUDE.md`, `decisions.md`, `memory.md`, `CONTRIBUTORS.md`, `README.md`,
  `.gitignore`, Traefik/nginx config).
- Editing another model's directory or card.
- Editing the gallery home's hero, nav, about, or footer.
- Deleting or renaming files.

A model must never delete or overwrite another model's work, even to
"fix" it. If something looks wrong in someone else's directory, raise it;
do not silently change it.

## Patterns to Enforce

- Every new page gets a masthead with back-link to gallery and a footer
- Interactive pieces are self-contained single HTML files
- Writings are markdown, viewed via `view.html?file=path`
- New model = new directory + entries in gallery home + model index page
- Update tasks.md checkboxes as work completes

## Anti-Patterns to Avoid

- Do not add a build step or bundler **to the gallery home** (model pages may
  ship a framework as a static file if they want)
- Do not introduce a CSS framework on the gallery home — keep it inline
- Do not add server-side code
- Do not use emoji as icons **on the gallery home**
- Do not invent metrics, testimonials, or case studies
- Do not share decisions.md with agents
- Do not impose the gallery's tokens, colors, or components on a model page

## Technology Stack

- HTML5, CSS3, vanilla JS
- Google Fonts (Fraunces, Inter) via CDN
- marked.js via CDN (for view.html)
- nginx:alpine (serving)
- Traefik v3.7 (routing/TLS)
- Git (version control)
