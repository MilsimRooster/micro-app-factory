# micro-app-factory

micro-app-factory is a Codex plugin for turning a rough idea, or a generated idea, into a portable static micro-app with deterministic QA and a shareable build receipt.

It is intentionally static-first: no accounts, no database, no deployment provider, and no framework required for the first useful version.

## What It Builds

- Utilities
- Quizzes
- Calculators
- Content tools
- Tiny games
- Landing/info apps

Each generated app includes:

- `index.html`
- `assets/css/styles.css`
- `assets/js/app.js`
- `README.md`
- `QA_REPORT.md`
- `BUILD_RECEIPT.md`

## Codex Workflow

Use the skill from Codex:

```text
Use $micro-app-factory to generate three tiny static app ideas.
```

Or bring an idea:

```text
Use $micro-app-factory.

Idea: a tiny calculator that helps freelancers estimate project buffers.
```

The skill should refine the idea, present a compact build spec, and wait for `Build it` before writing files.

## Local Script Usage

Generate an app:

```bash
python scripts/generate_static_app.py --idea examples/writer-habit-tracker.json --out generated
```

Run QA:

```bash
python scripts/qa_static_app.py generated/writer-habit-tracker --format markdown --out generated/writer-habit-tracker/QA_REPORT.md
```

Write a receipt:

```bash
python scripts/build_receipt.py generated/writer-habit-tracker --qa generated/writer-habit-tracker/QA_REPORT.md
```

Open `generated/writer-habit-tracker/index.html` in a browser.

## Included Demo Apps

This repo includes two generated demo apps so reviewers can inspect the output shape immediately:

- `demo/writer-habit-tracker`
- `demo/launch-readiness-quiz`

Each demo includes its generated source, `QA_REPORT.md`, and `BUILD_RECEIPT.md`.

## Validate the Repo

```bash
python -m py_compile scripts/generate_static_app.py scripts/qa_static_app.py scripts/build_receipt.py tests/test_micro_app_factory.py
python -m unittest discover -s tests -p "test*.py" -v
python scripts/qa_static_app.py demo/writer-habit-tracker --format markdown
python scripts/qa_static_app.py demo/launch-readiness-quiz --format markdown
```

## Plugin Shape

```text
micro-app-factory/
  .codex-plugin/plugin.json
  skills/micro-app-factory/SKILL.md
  skills/micro-app-factory/agents/openai.yaml
  scripts/
  assets/templates/static/
  references/
  examples/
  demo/
  tests/
```

## QA Philosophy

The default gate is boring on purpose:

- required files exist
- metadata is present
- links do not point to missing local files
- CSS includes responsive behavior
- JavaScript syntax passes `node --check` when Node is available
- basic accessibility structure is present

Browser screenshots, Playwright, Axe, Lighthouse, Sites, Vercel, Cloudflare Pages, Netlify, and GitHub Pages are optional follow-on layers, not hard requirements for v1.

## License

MIT
