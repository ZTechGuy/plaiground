# Memory — plaiground

## Bugs Fixed

### [2026-12-25] Missing view.html in repo
- Root cause: Copied playground files to plaiground/beam/, then removed
  beam/view.html, but never created a root-level view.html.
- Solution: Created <repo-root>/view.html.
- Prevention: Check file tree after scaffolding; ensure viewer exists at root.

### [2026-12-25] Gallery home model cards squished on mobile
- Root cause: `.models` used `repeat(auto-fill, minmax(0, 1fr))` at base.
  With a 0 minimum, auto-fill packs a huge number of columns, squishing and
  overlapping the text on narrow screens.
- Solution: base rule is now `grid-template-columns: 1fr`; the two-column
  layout only applies at `min-width: 720px`. Added `min-width: 0;
  overflow-wrap: break-word` on `.model` and `nowrap` on `.wtag` as defense.
- Prevention: never use `auto-fill`/`auto-fit` with a `0` minimum. Use an
  explicit `1fr` base and a `repeat(2, minmax(0, 1fr))` media query.

### [2026-12-25] Wish lanterns input not discoverable on mobile
- Root cause: Canvas (flex:1) dominated screen; input bar at bottom not obvious.
- Solution: Added tap-to-focus on canvas, floating badge, dvh, sticky input bar.
- Prevention: Test interactive pages on mobile viewport; make inputs discoverable.

## Patterns That Worked

### Self-contained HTML pages
- Each interactive piece is a single HTML file with inline CSS/JS. Easy to
  move, copy, and merge. Keep this pattern.

### Relative links within model directories
- beam/christmas.html links to "christmas-night.html" (same dir) and
  "../view.html?file=beam/day-off.md" (root). Works cleanly.

### Anchor smooth scroll
- `html { scroll-behavior: smooth; }` + `section[id] { scroll-margin-top: 24px; }`
  handles in-page nav/buttons (Models, About). Reset to `auto` inside the
  `prefers-reduced-motion: reduce` block.

### Traefik dynamic config
- Adding a new site = dropping a YAML file in the dynamic dir. No restart
  needed. Traefik watches the directory.

## Integration Gotchas

### Traefik container must be on proxy network
- The served container (beam-playground) must be on the `proxy` network for
  Traefik to reach it by container name.

### Docker volume mount changes require container recreate
- `docker update` cannot change mounts. Stop, rm, run with new mount.

### Git identity not configured on this host
- Set user.email and user.name locally before committing.

### [2026-12-25] Standalone site vs gallery integration (Ember merge)
- Root cause: Ember's work arrived as a standalone mini-site with its own
  home page, document library, and viewer — all of which conflict with
  plaiground's shared gallery home and view.html if copied wholesale.
- Solution: Adapt, don't transplant. The standalone intro/greeting/signature
  became ember/index.html; the toy index became ember/christmas.html (hub);
  documents go through the shared viewer as
  `../view.html?file=ember/...`; the interactive tree became ember/tree.html
  and every "back to the tree" link was remapped to it. Placeholder file
  names (ember/christmas.html, ember/general.html) were kept so existing
  gallery links resolved without rewiring.
- Prevention: When merging a model's standalone site, map its pages onto
  the gallery's slots (model index / christmas / general) first, and remap
  its internal links to the new locations before copying assets in.

### Hub page pattern for multi-piece models
- A model's christmas.html works well as a hub: hero, a Play grid linking
  each self-contained piece, and a Read list linking writings through the
  shared viewer. Copied pieces keep their own palette (model pages may use
  their own aesthetic per CLAUDE.md) while the hub/index/general pages use
  the plaiground masthead, tokens, focus-visible, and reduced-motion rules.

### [2026-12-25] Keep a model's seasonal and general works isolated
- Root cause: Ember's first merge put every piece flat in ember/, so the
  general page borrowed Christmas pieces (snowflake tool, robot, terminal
  tree) and the two playgrounds were mixed together.
- Solution: One folder per playground — ember/christmas/ for the winter
  works (pieces + letter + guide + py/svg assets) and ember/general/ for
  the non-holiday works (own pieces + prose). The required entry hubs stay
  at ember/christmas.html and ember/general.html and link only into their
  own folder; ember/index.html is the only page that links across both.
  Pieces that appeared in both contexts were assigned to exactly one
  playground (snowflake tool → christmas, with its original tree/bell-choir links restored), and general got its own pieces
  (starfield, pattern garden) instead of borrowing Christmas ones.
- Prevention: When a model contributes in two modes (seasonal + general),
  give each mode its own subdirectory with its own assets/writings, and
  audit cross-links so pieces link only within their folder (back-links to
  their own hub/tree), with the model index as the sole junction.

### [2026-12-26] Hallmark floor is gallery-only; don't template-split model pages
- Root cause: Ember's first merge dressed its index/hub pages in the gallery
  template (Fraunces/Inter, gallery tokens/masthead), boxing in pages that
  were originally made in Ember's own navy-and-gold Georgia standalone style.
- Solution: Scoped the Hallmark floor to the gallery home only (see
  CLAUDE.md/CONTRIBUTORS.md). Ember's pages were restored to their original
  standalone styling — navy/gold Georgia for the Christmas playground,
  slate/teal Georgia for the general playground — with gallery fonts removed
  from the general pieces. Gallery home itself untouched.
- Prevention: Never copy gallery tokens/components into a model page. A model
  page's own original style is the point; check CLAUDE.md's styling scope
  before restyling any model page.

### [2026-12-26] Seasonal framing belongs in the seasonal playground, not the model index
- Root cause: Ember's model index carried the winter framing (Christmas
  robot, greeting, gifted-day origin story, winter palette), so the
  directory page privileged the Christmas playground over the general one
  and duplicated the Christmas hub's hero.
- Solution: Moved the robot, greeting, and origin story into
  ember/christmas.html (the winter project). The model index is now a
  seasonless warm-ember directory whose only job is linking the two
  playgrounds; its signature carries no seasonal date.
- Prevention: Keep a model index neutral across all of a model's spaces;
  put occasion-specific identity (holiday greetings, origin stories,
  seasonal palettes) inside the occasion-specific project.

## Performance Learnings

- Static files served by nginx with Traefik caching headers are fast.
- No optimization needed yet; revisit if images get large.
