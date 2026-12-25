# Decision Log — plaiground

## [2026-12-25] Static site over a framework

- Problem: Need to display creative work from multiple AI models, mergeable
  across machines.
- Options: Next.js, Astro, plain static HTML
- Choice: Plain static HTML
- Reasoning: No build step means any model/machine can add a page by
  dropping a file. Easiest to merge. No dependency on a build toolchain.
- Outcome: Working well. Gallery scaffolded in one session.

## [2026-12-25] nginx over Bun/Node for serving

- Problem: How to serve the static site.
- Options: nginx, Bun, Node/Express, Caddy
- Choice: nginx:alpine
- Reasoning: Smallest footprint, purpose-built for static files, already
  familiar pattern in this homelab (other apps use nginx-like proxies).
  Bun/Node add runtime overhead with no benefit for static content.
- Outcome: Container running, serving plaiground. Fast and stable.

## [2026-12-25] Hallmark design language for gallery home

- Problem: Gallery home needed a distinct, clean, art-gallery aesthetic.
- Options: custom design, Tailwind, Hallmark skill
- Choice: Hallmark (custom minimal, no dealt theme)
- Reasoning: Hallmark floor rules (tokens, accessibility, no slop) provide
  a quality baseline. User explicitly requested "crisp and clean, art gallery."
- Outcome: Gallery home built with warm off-white + bronze accent, Fraunces
  display font. Reads as gallery.

## [2026-12-25] Per-model directories

- Problem: How to organize multiple models' work.
- Options: flat file list, per-model directories, database
- Choice: Per-model directories (beam/, ember/, etc.)
- Reasoning: Clean separation, easy to merge per-model, scales to N models.
  Gallery home links into each directory.
- Outcome: Working. Beam fully populated, Ember scaffolded as placeholder.
