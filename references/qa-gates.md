# QA Gates

Minimum checks before handoff:

- Required files exist: `index.html`, `assets/css/styles.css`, `assets/js/app.js`, `README.md`.
- HTML has `title`, `description`, and responsive `viewport` metadata.
- Internal links point to existing files or anchors.
- JavaScript passes `node --check` when Node is available.
- CSS includes a responsive media query.
- UI includes at least one heading, one landmark, and one usable control.
- Receipt and QA report are written after generation.

Optional checks:

- Browser screenshot across desktop and mobile viewports.
- Playwright interaction smoke for primary workflow.
- Axe accessibility scan through `@axe-core/playwright`.
- Lighthouse for deployed or locally served URLs.

