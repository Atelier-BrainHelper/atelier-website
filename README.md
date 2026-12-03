# atelier-website

The public website of [Atelier](../atelier-docs/README.md), a free, native,
local-first app for pages, databases and whiteboards: what it is, a working
sketch of the app, the roadmap, how it compares with other apps, and the
download links.

**For whom**: anyone who changes the site. The reasons behind it are in
[ADR 0040](../atelier-docs/adr/0040-public-website.md).

## How it works

- One page, `index.html`, in plain HTML, CSS and JavaScript. No build
  step: open the file in a browser to see it.
- GitHub Pages serves the `main` branch as it is (`.nojekyll` turns off
  Jekyll). Work happens on `proto`, like in the other repositories, and
  reaches the site when it is merged into `main`.
- Files next to the page:
  - `icon.png`: the app's icon, 128 px;
  - `grain.png`: the paper's grain, the same texture as the app's;
  - `fonts/Lilex-Regular.woff2`: Lilex 2.630, the app's code font, with
    its licence (`fonts/OFL.txt`).

## Where to find what in `index.html`

- `<style>`: the site first, then the app sketch (`/* the app window */`),
  then "Coming from…".
- The SVG sprite at the top of `<body>`: every Lucide icon the page uses.
- The scripts at the end of `<body>`:
  - the visitor's system (the window's buttons, the download button);
  - the app sketch (opening a document, dragging whiteboard cards);
  - "Coming from…" (the facts about each app are in the `apps` list).

## Checks

```bash
scripts/check.sh
```

It checks that every file the page points to exists, that every icon it
uses is in the sprite, and that the page only loads from the hosts it is
allowed to.
