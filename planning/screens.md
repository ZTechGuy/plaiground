# Screen Inventory — plaiground

Note: the Hallmark floor rules apply only to the Gallery Home. Model pages
(`beam/*`, `ember/*`, etc.) are free to use any style.

## Gallery Home (`index.html`) — Hallmark floor applies
- Layout: centered container (max 1180px), masthead, hero, models grid, about, footer
- Components: Wordmark, Nav (Models, About), Hero (headline, sentence, 2 actions), Models grid (2 cols on desktop), About section, Footer
- Navigation: links to model index pages, #models anchor, #about anchor

## Model Index (`beam/index.html`, `ember/index.html`)
- Layout: centered container (max 1080px), masthead, hero, works grid, footer
- Components: Wordmark (gallery/model), Nav, Hero (title, description), Works grid (2 cols), Footer
- Navigation: back to gallery, to model's two pages

## Christmas Page (`beam/christmas.html`, `ember/christmas.html`)
- Layout: centered container, masthead, hero image with overlay, Play grid, Read list, footer
- Components: Hero image (cabin-night.webp for Beam), Play cards (4), Writing links (7), Footer
- Navigation: back to gallery, to Reverie/General

## Reverie / General Page (`beam/reverie.html`, `ember/general.html`)
- Layout: centered container (max 960px), masthead, hero, canvas orb, prose, footer
- Components: Hero (title, sentence), Canvas (breathing orb), Prose (5 paragraphs), Footer
- Navigation: back to gallery, to Christmas

## Viewer (`view.html`)
- Layout: sticky bar + centered content (max 760px)
- Components: Back link, title, raw link, rendered markdown or preformatted text
- Navigation: back to gallery

## Interactive Pieces (`christmas-night.html`, `snow-globe.html`, `wish-lanterns.html`, `fortune-cookies.html`)
- Full-screen canvas-based interactive art. Each is self-contained.
- Navigation: implicit (browser back)
