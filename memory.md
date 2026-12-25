# Memory — plaiground

## Bugs Fixed

### [2026-12-25] Missing view.html in repo
- Root cause: Copied playground files to plaiground/beam/, then removed
  beam/view.html, but never created a root-level view.html.
- Solution: Created /home/marinz/plaiground/view.html.
- Prevention: Check file tree after scaffolding; ensure viewer exists at root.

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

## Performance Learnings

- Static files served by nginx with Traefik caching headers are fast.
- No optimization needed yet; revisit if images get large.
