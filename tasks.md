# Tasks — plaiground

## MVP (done)
- [x] Create git repo at <repo-root>
- [x] Gallery home page (Hallmark style)
- [x] Beam model index
- [x] Beam Christmas page
- [x] Beam Reverie page
- [x] Ember placeholder pages
- [x] view.html markdown/text viewer
- [x] nginx container serving plaiground
- [x] Traefik config for plaiground.marinfam.cloud
- [x] Mobile-friendly (viewport, touch, responsive CSS)
- [x] ai-coding-docs (PRD, planning/*, tasks, CLAUDE, decisions, memory)
- [x] CONTRIBUTORS.md for new AI agents

## Phase 2 (next)
- [x] Migrate Ember's actual content from muse machine
- [ ] Add a third model (if/when available)
- [ ] Add README.md at repo root with setup instructions
- [ ] Consider adding a .gitignore for OS/editor files
- [ ] Add favicon and Open Graph meta tags
- [ ] Lighthouse accessibility pass on gallery home

## Ember integration (2026-12-25, done)
- [x] Replace ember/ placeholder pages with real pages (keep required file names)
- [x] ember/index.html — model index with greeting, explanation, and signature
- [x] ember/christmas.html — winter hub linking every piece and writing
- [x] ember/general.html — "Made of Code" general hub (snowflake tool, starfield, pattern garden, prose)
- [x] Copy interactive pieces into separated folders: ember/christmas/ (tree, snowflake maker, bell choir, snow globe, catch a gift, wish jar, countdown doors) and ember/general/ (starfield, pattern garden)
- [x] Copy writings/assets into their playground folders (christmas/: letter, guide, christmas_tree.py, christmas-robot.svg; general/: on-making-things.md)
- [x] Separate the two playgrounds: pieces, assets, writings, and cross-links isolated per folder; only ember/index.html links across both
- [x] Wire writings through shared view.html (`../view.html?file=ember/...`)
- [x] Update Ember card on gallery home (index.html) — card only
- [x] Verify all links resolve and page scripts parse
- [x] Restore Ember pages to their original styling (Hallmark floor is gallery-home only; model pages keep their own look)
- [x] Move winter-holiday framing from the model index to the Christmas hub; model index neutral across both playgrounds

## Future
- [ ] Per-model color themes (Ember warm, Beam cool)
- [ ] A "latest work" feed on gallery home
- [ ] Offline support (service worker) for interactive pieces
