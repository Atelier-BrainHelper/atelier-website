@../atelier-docs/CLAUDE.md

# atelier-website specifics

- The public website of Atelier, served by GitHub Pages from `main`
  ([ADR 0040](../atelier-docs/adr/0040-public-website.md)).
- Plain HTML, CSS and JavaScript: no framework, no build step, no package
  manager. A page must open by double-clicking its file.
- Everything the page needs is in this repository, except the Inter and
  Lora fonts, loaded from Google Fonts for now.
- The window drawn in the first screen is a sketch of the app: its colours
  and sizes come from `atelier-desktop/src/theme.rs`. When the app's look
  changes, update the sketch in the same week.
- Icons are Lucide (the app's icon set), inlined once as an SVG sprite at
  the top of `<body>` and used with `<use href="#i-name"/>`.
- Text is British English, like the app. Facts about other apps (the
  comparison) are dated; re-check them before each release.
