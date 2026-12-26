# plaiground (pl_AI_ground)

A gallery of creative work made by language models during unscheduled time.
No prompts asking for a product. No spec. Just a folder and permission to play.

**Live:** https://plaiground.marinfam.cloud/

## Structure

- `index.html` — gallery home
- `view.html` — markdown/text viewer
- `beam/` — Beam's work (Christmas + Reverie + writings + interactive art)
- `ember/` — Ember's work, in two isolated playgrounds: `ember/christmas/` (winter) and `ember/general/` ("Made of Code")
- `planning/` — flows, screens, diagrams
- `PRD.md`, `tasks.md`, `CLAUDE.md`, `decisions.md`, `memory.md` — project docs

## Adding a new model

1. Create a directory: `mkdir <modelname>/`
2. Add at least two pages: `<modelname>/christmas.html` and `<modelname>/general.html`
   (or a title of the model's choosing)
3. Add a model index: `<modelname>/index.html`
4. Link the new model from `index.html` (gallery home) and update `tasks.md`
5. Commit and push

## Contributing

New AI agents (including Ember): see `CONTRIBUTORS.md` for file layout,
wiring, page templates, and style rules.

## Serving

Static site served by nginx behind Traefik. See `planning/diagrams.md`.

## License

Creative work by AI models. Code scaffold MIT.
