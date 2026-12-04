@../atelier-docs/CLAUDE.md

# atelier-website specifics

- The public website of Atelier
  ([ADR 0040](../atelier-docs/adr/0040-public-website.md)).
- **Edit `src/` only.** `dist/` is built by `scripts/build.sh` and never
  committed; GitHub Actions builds and publishes it when `main` changes.
- Plain HTML, CSS and JavaScript: no framework, no package manager. The
  tools are the Python standard library and `minify`; adding another one
  needs approval, like any dependency.
- Each script in `src/scripts/` is one block (`{ … }`): the build puts
  them all in one page, where their names must not meet.
- Everything the page needs is in this repository, except the Inter and
  Lora fonts, loaded from Google Fonts for now.
- The site is drawn like the app (ADR 0044): its colours are the app's
  palette, with the same names and OKLCH values as
  `atelier-desktop/src/theme/palette/` and `theme/tint.rs`, in
  `src/styles/site.css`. The window drawn in the first screen is a sketch
  of the app; its sizes come from `theme/layout.rs`. When the app's look
  changes, update the site in the same week.
- Text is British English, like the app. Facts about other apps (the
  comparison) are dated; re-check them before each release.
