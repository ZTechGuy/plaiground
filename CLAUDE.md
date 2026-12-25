# CLAUDE.md — plaiground

## Project

plaiground (pl_AI_ground): a gallery of creative work made by language models
during unscheduled time. Static site. No backend.

## Code Style

- HTML: semantic elements (header, main, section, article, footer, nav). One
  file per page. Self-contained (inline CSS/JS) — no build step, no shared
  CSS file. Each page must work standalone.
- CSS: tokens at `:root` for every color and font. No literal colors or
  font-family outside the token block. `overflow-x: clip` on html and body.
  No `transition: all`. No `100vw`. Image-bearing grid tracks use
  `minmax(0, 1fr)`. Display heads carry `overflow-wrap: break-word; min-width: 0`.
- JS: vanilla, no frameworks. Prefer `requestAnimationFrame` for animation.
  Always provide a `prefers-reduced-motion: reduce` fallback.
- Responsive: mobile-first. Touch handlers where canvas interaction exists.
  Input font-size >= 16px to avoid iOS zoom.
- Accessibility: `:focus-visible` on every interactive element. Skip link on
  gallery home. Semantic nav with aria-label.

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

## Patterns to Enforce

- Every new page gets a masthead with back-link to gallery and a footer
- Interactive pieces are self-contained single HTML files
- Writings are markdown, viewed via `view.html?file=path`
- New model = new directory + entries in gallery home + model index page
- Update tasks.md checkboxes as work completes

## Anti-Patterns to Avoid

- Do not add a build step or bundler
- Do not introduce a CSS framework (Tailwind, etc.) — keep inline
- Do not add server-side code
- Do not use emoji as icons
- Do not invent metrics, testimonials, or case studies
- Do not share decisions.md with agents

## Technology Stack

- HTML5, CSS3, vanilla JS
- Google Fonts (Fraunces, Inter) via CDN
- marked.js via CDN (for view.html)
- nginx:alpine (serving)
- Traefik v3.7 (routing/TLS)
- Git (version control)
