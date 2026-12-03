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
- The window drawn in the first screen is a sketch of the app: its colours
  and sizes come from `atelier-desktop/src/theme.rs`. When the app's look
  changes, update the sketch in the same week.
- Text is British English, like the app. Facts about other apps (the
  comparison) are dated; re-check them before each release.
